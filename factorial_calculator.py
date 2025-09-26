import streamlit as st

users = ["admin","huy","HUY","Huy"]

def fact(n):
    if n == 0 or n == 1:
        return 1
    return n*fact(n-1)

def login():
    st.write("Enter :blue-badge[admin] or :blue-badge[huy] to try")
    username = st.text_input("Enter your username:")
    if st.button("Log in"):
        if username:
            if username in users:
                st.session_state.logged_in = True
                st.session_state.user_name = username
                st.rerun()
            else:
                st.session_state.logged_in = False
                st.session_state.user_name = username
                st.warning(f"{st.session_state.user_name} have no authority to access")
                gif_url_2 = "https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExNThzaDkwazhhOW1paWExN2luZ2ZiYXBrZ3F1ZWwzMTZ1cGp3OWVxaiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/YOkrK8agZLEk2cXeLi/giphy.gif"
                st.image(gif_url_2, use_container_width=True)
        else:
            st.warning("Please enter your username")

def factorical_calculator():
    st.markdown(f"**Good morning {st.session_state.user_name}**")
    number = st.number_input("Enter a number:",min_value=0,max_value=900)
    if st.button("Calculate"):
        result = fact(number)
        st.write(f"The factorial of {number} is {result}")
    st.image(r"D:\AIO2025\Module 1\Code\Project 1-1\bonus.jpg",use_container_width=True)
    if st.button("Sign out"):
        st.session_state.logged_in = False
        st.session_state.user_name = ""
        st.rerun()
    
def main():
    st.title(":red[Factorial Calculator]")
    # Khởi tạo tham số session
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""
    
    if st.session_state.logged_in:
        factorical_calculator()
    else:
        login()
        
if __name__ == '__main__':
    main()
