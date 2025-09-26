import streamlit as st
st.title("Project 1")
st.title("Project 2")

# Show texts
st.header('This is a header')
st.subheader('This is a subheader')
st.text('This is a normal text')
st.caption('I love AIVN')

st.divider()
# Markdown
st.markdown('# Heading 1')
st.markdown('## Heading 2')
st.markdown('[AIVN](https://aivn.com)')
st.markdown(""" 
            1. Machine Learning
            2. Deep Learning
            """)
st.markdown(r"$\sqrt{2x+2}$")
st.latex(r"\sqrt{2x+2}")
st.code(""" import numpy as np
        arr = np.array([1,2,3])
        """, language='python')
st.divider()
st.write('hello')
st.write('## Heading 2')
st.write(r"$\sqrt{2x+2}$")

st.divider()
# Media
st.logo(r"C:\Users\leno\Downloads\main-Ch2z8yWI.jpg")
st.image(r"C:\Users\leno\Downloads\main-Ch2z8yWI.jpg", 
         caption='AIVN', width=300)
st.video(r"C:\Users\leno\Downloads\M01W04 - Project 1.1 Basic Web and Streamlit for Simple Deployment.mp4")

# Input
status = st.checkbox('I agree')
if status:
        st.write('You agreed')
        
st.radio('Color',
         ['Yellow','Blue','Black'],
         captions=['Vàng','Xanh','Đen'])
st.selectbox('Contact', 
             ('Email','Phone','Address'))
colors = st.multiselect('Models',
               ['GPT','Gemini','Claude'])

st.write(colors)
st.divider()

number = st.select_slider('Number:',
                 options=[10,50,100])
st.write('You selected:', number)
st.slider('Value:',
          min_value=0,
          max_value=1000,
          step=10)
name = st.text_input('Your name:')
st.write(name)
age = st.number_input('Your age:')
if st.button('Tăng'):
        age += 1
st.write(age)

if st.button('Say hello'):
        st.write('Hello')
else:
        st.write('Goodbye')
st.link_button('Go to AIVN', 
               'https://github.com/Huy-Vu-Quang')
# Chatbot
# st.chat_input('Say something')
uploaded_file = st.file_uploader('Choose a file',
                 accept_multiple_files=True)
for file in uploaded_file:
        file.read()
        st.write(file.name)

st.divider()
import pandas as pd
import numpy as np

df = pd.DataFrame(
        np.random.randn(10,5),
        columns=['A','B','C','D','E'])
st.bar_chart(df)

if st.button('Họ và tên'):
        st.session_state['key'] = 'Huy'
        st.write(st.session_state['key'])
else:
        st.session_state['key'] = 'Vu'

