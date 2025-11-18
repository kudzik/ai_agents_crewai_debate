from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class MyCustomToolInput(BaseModel):
    """Input schema for MyCustomTool."""

    argument: str = Field(..., description="Description of the argument.")


class MyCustomTool(BaseTool):
    name: str = "Name of my tool"
    description: str = "Dokładny opis zastosowania danego narzędzia. Twój agent będzie potrzebował tej informacji, aby z niego korzystać."
    args_schema: Type[BaseModel] = MyCustomToolInput

    def _run(self, argument: str) -> str:
        # Implementation goes here
        return "Oto przykład wyniku działania narzędzia, zignoruj ​​go i przejdź dalej."
