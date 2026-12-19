from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from typing import TypedDict,Optional,Annotated,Literal
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite")
class Review(TypedDict):
    key_themes: Annotated[list[str], "The main themes or topics discussed in the review"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[Literal["positive", "negative"], "The sentiment of the review, either positive or negative"]
    pros: Annotated[Optional[list[str]], "A list of positive aspects mentioned in the review"]
    cons: Annotated[Optional[list[str]], "A list of negative aspects mentioned in the review"]
structured_output = model.with_structured_output(Review)
result = structured_output.invoke("I recently purchased the Samsung Galaxy smartphone, which comes with 12GB RAM, 256GB storage, and a powerful Snapdragon processor. The phone offers excellent performance, and switching between multiple applications is incredibly smooth. Its AMOLED display produces vibrant colours, and the camera takes beautiful pictures, even in portrait mode. However, the battery drains faster than expected during gaming, and the phone sometimes becomes noticeably hot. The 5000mAh battery is decent for normal usage, but the charging speed could have been better. Despite these drawbacks, I am quite happy with the overall performance, premium design, and features offered at this price.")
print(result) 