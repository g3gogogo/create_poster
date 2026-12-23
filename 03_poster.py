import os
import base64
from openai import OpenAI
import streamlit as st

os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
)

st.title('🎁 제품 홍보 포스터 생성기')
keyword = st.text_input("키워드를 입력하세요.")

result = None

if st.button('생성하기🔥'):
    with st.spinner('생성 중🔥'):
        response =  client.responses.create(
            model="gpt-6-luna",
            instructions="입력 받은 키워드에 대한 솔깃한 제품 홍보 문구를 150자 이내로 작성해줘.",
            input=keyword,
            # temperature=.9,
            # reasoning={"effort": "none"},
        )
        result = response.output_text
        
        st.write(result)

    # if st.button("포스터 생성🔥"):
    with st.spinner("포스터 생성 중🔥"):
        img = client.images.generate(
            model="gpt-image-2.6-flare",
            prompt=result,
            n=1,
            size = "1024x1792",
        )

        image_bytes = base64.b64decode(img.data[0].b64_json)
        
        st.image(image_bytes)