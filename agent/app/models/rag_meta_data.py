from typing import Literal
from pydantic import BaseModel, Field


class RagMetaData(BaseModel):
    company: str = Field(description="Name of the company for which financial document is given"),
    doc_type: Literal["10-Q", "10-K"] = Field(description="Type of the doc, only can be `10-Q` or `10-K`"), 
    fiscal_year: str = Field(description="For which year this financial document is given "), 
    fiscal_quarter: Literal["Q1", "Q2", "Q3", "Q4", "FY"] = Field(description="For which financial quarter this doc is present")