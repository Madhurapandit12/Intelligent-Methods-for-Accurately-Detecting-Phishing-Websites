import streamlit as st
import numpy as np
import pandas as pd
from sklearn import metrics 
import warnings
import pickle
warnings.filterwarnings('ignore')
from feature import FeatureExtraction
import time

# Security
#passlib,hashlib,bcrypt,scrypt
import hashlib
def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def check_hashes(password,hashed_text):
    if make_hashes(password) == hashed_text:
        return hashed_text
    return False

# DB Management
import sqlite3 
conn = sqlite3.connect('data.db')
c = conn.cursor()
# DB  Functions
def create_usertable():
    c.execute('CREATE TABLE IF NOT EXISTS userstable(username TEXT,password TEXT)')


def add_userdata(username,password):
    c.execute('INSERT INTO userstable(username,password) VALUES (?,?)',(username,password))
    conn.commit()

def login_user(username,password):
    c.execute('SELECT * FROM userstable WHERE username =? AND password = ?',(username,password))
    data = c.fetchall()
    return data


def view_all_users():
    c.execute('SELECT * FROM userstable')
    data = c.fetchall()
    return data

def main():
    st.subheader('Intelligent Methods for Accurately Detecting Phishing Websites')
    st.sidebar.subheader("Sandip Institute of Technology and Research Center, Nashik")
    st.sidebar.subheader("Department of Computer Engineering")
    menu = ["Home","Login","SignUp"]
    choice = st.sidebar.selectbox("Menu",menu)
    if choice == "Home":
        st.markdown('<div style="text-align: justify;">Phishing remains a prevalent cyber threat, posing significant risks to individuals and organizations worldwide. Phishing attacks often involve deceptive URLs that mimic legitimate websites, making it challenging for users to discern their malicious nature. As traditional methods of detecting phishing URLs struggle to keep pace with evolving tactics, machine learning (ML) has emerged as a promising solution. ML leverages advanced algorithms and models to analyze patterns, features, and behaviors associated with phishing URLs, offering a dynamic and proactive approach to identification. In this overview, we delve into the key principles, challenges, techniques, and advancements in phishing URL detection using machine learning. </div>', unsafe_allow_html=True)
        st.image("Architecture.png")
        st.markdown('<div style="text-align: justify;">Despite its promise, phishing URL detection using machine learning faces several challenges. One major hurdle is the ever-changing landscape of phishing techniques. Adversaries employ sophisticated methods, such as polymorphic URLs and domain generation algorithms, to evade detection. Additionally, the imbalanced nature of labeled datasets, where legitimate URLs significantly outnumber phishing URLs, can lead to biased models that struggle to accurately identify malicious links. Moreover, attackers continuously refine their strategies to mimic legitimate URLs more convincingly, making it difficult for traditional feature-based models to keep up. The rapid evolution of phishing campaigns requires ML models to be adaptive and resilient, posing a challenge for static detection approaches. </div><br>', unsafe_allow_html=True)
    
    elif choice == "Login":
        st.sidebar.subheader("Please Enter Valid Credentials")

        username = st.sidebar.text_input("User Name")
        password = st.sidebar.text_input("Password",type='password')
        
        if st.sidebar.checkbox("Login/Logout"):
            create_usertable()
            hashed_pswd = make_hashes(password)
            result = login_user(username,check_hashes(password,hashed_pswd))
            if result:
                st.sidebar.success("Login Success")    
                file = open("pickle/model.pkl","rb")
                gbc = pickle.load(file)
                file.close()
                url = st.text_input("Enter the URL:")
                if st.button("Check"):
                    if url:
                        with st.spinner('Reading URL...'):
                            time.sleep(3)
                        with st.spinner('Extracting URL FeatureExtraction...'):
                            time.sleep(3)
                        with st.spinner('Making Prediction...'):                        
                            obj = FeatureExtraction(url)
                            x = np.array(obj.getFeaturesList()).reshape(1,30) 
                            y_pred =gbc.predict(x)[0]
                            y_pro_phishing = gbc.predict_proba(x)[0,0]
                            y_pro_non_phishing = gbc.predict_proba(x)[0,1]
                            pred = "It is {0:.2f} % safe to go ".format(y_pro_non_phishing*100)
                            if y_pro_non_phishing >0.5:
                                st.success(pred)
                            else:
                                st.error(pred)
            else:
                st.warning("Incorrect Username/Password")
        else:
            st.warning("Incorrect Username/Password")
            
    elif choice == "SignUp":
        st.subheader("Create New Account")
        new_user = st.text_input("Username")
        new_password = st.text_input("Password",type='password')

        if st.button("Signup"):
            if new_user != '' and new_password!='':
                create_usertable()
                add_userdata(new_user,make_hashes(new_password))
                st.success("You have successfully created a valid Account")
                st.info("Go to Login Menu to login")
            else:
                st.warning("Please Enter valid Data")

if __name__ == '__main__':
	main()