import streamlit as st

st.set_page_config(page_title='Academic Portfolio', page_icon='🎓', layout='wide')

st.title('Academic Portfolio - Dr. Nabeela Atoum')
st.subheader('PhD Yarmouk University | QRTA Diploma Scholar')

st.sidebar.header('Navigation')
option = st.sidebar.radio('Go to', ['Biography & Profile', 'Academic Profile & Research', 'Queen Rania Academy Evidence', 'Interactive Tools & CV'])

if option == 'Biography & Profile':
    st.header('About Me')
    st.write('Dedicated educator and researcher highlighting academic footprint, teaching design, and digital platforms.')
