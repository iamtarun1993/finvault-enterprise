from typing import Literal
from pydantic import BaseModel, Field
from qdrant_client import models


class RagMetaData(BaseModel):
    company: str = Field(
        description="Name of the company for which financial document is given"
    )
    doc_type: Literal["10-Q", "10-K"] | None = Field(
        default=None,
        description="Type of the doc, only can be `10-Q` or `10-K`",
    )
    fiscal_year: int | None = Field(
        default=None,
        description="For which year this financial document is given",
    )
    fiscal_quarter: Literal["Q1", "Q2", "Q3", "Q4", "FY"] | None = Field(
        default=None,
        description="For which financial quarter this doc is present",
    )

    def generate_query_filter(self):
        conditions = [
            models.FieldCondition(
                key="company",
                match=models.MatchText(text=self.company),
            )
        ]
        if self.doc_type is not None:
            conditions.append(
                models.FieldCondition(
                    key="doc_type",
                    match=models.MatchValue(value=self.doc_type),
                )
            )
        if self.fiscal_year is not None:
            conditions.append(
                models.FieldCondition(
                    key="fiscal_year",
                    match=models.MatchValue(value=self.fiscal_year),
                )
            )
        if self.fiscal_quarter is not None:
            conditions.append(
                models.FieldCondition(
                    key="fiscal_quarter",
                    match=models.MatchValue(value=self.fiscal_quarter),
                )
            )

        return models.Filter(must=conditions)