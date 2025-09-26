import streamlit as st

users = ["admin","huy","HUY","Huy"]

def fact(n):
    if n == 0 or n == 1:
        return 1
    return n*fact(n-1)

def login():
    st.title("LOG IN PAGE")
    username = st.text_input("Enter your username:")
    if st.button("Log in"):
        if username:
            if username in users:
                st.session_state.logged_in = True
                st.session_state.user_name = username
            else:
                st.session_state.logged_in = False
                st.session_state.user_name = username
                st.warning(f"{st.session_state.user_name} have no authority to access")
        else:
            st.warning("Please enter your username")

def factorical_calculator():
    st.write(f"Good morning {st.session_state.user_name}")
    number = st.number_input("Enter a number:",min_value=0,max_value=900)
    if st.button("Calculate"):
        result = fact(number)
        st.write(f"The factorial of {number} is {result}")
    if st.button("Sign out"):
        st.session_state.logged_in = False
        st.session_state.user_name = ""
        st.rerun()
    
def main():
    st.title("Factorial Calculator")
    # Khởi tạo tham số session
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    
    if "username" not in st.session_state:
        st.session_state.user_name = ""
    
    if st.session_state.logged_in:
        factorical_calculator()
    else:
        login()
        
if __name__ == '__main__':
    main()
