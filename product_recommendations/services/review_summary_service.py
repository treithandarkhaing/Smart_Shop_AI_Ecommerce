from openai import OpenAI
from django.conf import settings

from product_recommendations.models import (
    Product,
    ProductReview,
    ReviewSummary,
)

client = OpenAI(api_key=settings.OPENAI_API_KEY)

class ReviewSummaryService:
    """
    AI-powered review summarization service
    """

    def __init__(self, product):
        self.product = product

    def build_prompt(self, reviews):
        review_text = "\n".join(
            f"- Rating: {r.rating}, Review: {r.comment}"
            for r in reviews
        )

        return f"""
You are an AI assistant summarizing customer reviews for an e-commerce product.

Customer Reviews:
{review_text}

TASK:
1. Summarize the overall customer feedback.
2. List key PROS (bullet points).
3. List key CONS (bullet points).
4. Determine overall sentiment (Positive, Neutral, or Negative).

Return the response in the following format:

Summary:
<short paragraph>

Pros:
- point 1
- point 2

Cons:
- point 1
- point 2

Sentiment:
<Positive | Neutral | Negative>
"""

    def generate_summary(self):
        reviews = ProductReview.objects.filter(product=self.product)

        if not reviews.exists():
            return None

        prompt = self.build_prompt(reviews)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You summarize product reviews."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,
        )

        content = response.choices[0].message.content

        # Simple parsing (robust enough for coursework)
        summary = self._parse_section(content, "Summary:")
        pros = self._parse_section(content, "Pros:")
        cons = self._parse_section(content, "Cons:")
        sentiment = self._parse_section(content, "Sentiment:")

        ReviewSummary.objects.update_or_create(
            product=self.product,
            defaults={
                "summary_text": summary,
                "pros": pros,
                "cons": cons,
                "sentiment": sentiment,
            },
        )

        return content

    def _parse_section(self, text, section):
        try:
            return text.split(section)[1].split("\n\n")[0].strip()
        except IndexError:
            return ""
