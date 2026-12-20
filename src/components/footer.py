import streamlit as st

def footer_home():
    st.markdown("""
        <div style="margin-top: 2rem; display: flex; gap: 6px; justify-content: center; align-items: center;">
            <p style="font-weight: bold; color: #31333F; margin: 0;">
                Created with ❤️ by <span style="color: black ;">Shree</span>
            </p>
        </div>
    """, unsafe_allow_html=True)

def footer_dashboard():
   
    
    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; items-align:center">
                  <p style="font-weight: bold; color: black; margin: 0;">
                       Created with ❤️ by <span style="color: black ;">Shree</span>
        </div>
                
                """, unsafe_allow_html=True)