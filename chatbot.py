import streamlit as st

# Page setup
st.set_page_config(page_title="Sri Ramakrishna New Ladies Hostel Chatbot", layout="wide")
st.markdown("<h1 style='text-align: center;'>Sri Ramakrishna New Ladies Hostel Chatbot</h1>", unsafe_allow_html=True)

# Initialize chat history
if 'messages' not in st.session_state:
    st.session_state['messages'] = []

# Keyword-based professional Q&A
qa_dict = {
    # Greetings / small talk
    "hi": "Hello! Welcome to Sri Ramakrishna Ne Ladies Hostel. How can I help you today?",
    "hello": "Hello! How can I assist you regarding the hostel?",
    "hey": "Hey! Do you have any questions about the hostel facilities or rules?",
    "thank": "You're welcome! 😊 Do you have any more questions?",
    
    # Hostel Admission & Fees
    "apply": "You can apply for a hostel room by visiting the college or hostel directly.",
    "fee": "The hostel fee is 40,000 INR per semester and 80,000 INR per year.",
    "late payment": "Yes, there are penalties for late payment of fees.",
    "change room": "Room changes are allowed only in some cases, subject to availability.",
    "single room": "Currently, only shared rooms are available.",
    "roommate": "6 Roommates per room of same department",
    "furnished": "Yes, all rooms are furnished.",
    "wifi": "Wi-Fi is not available in rooms/hostel campus",
    "furniture": "You may bring personal items, but not heavy or large furniture or devices.",
    "food menu": "Please do check the entire food menu in the hostel website",
    
    # Facilities & Services
    "warden": "There are 2 wardens who maintain and supervise all students.",
    "laundry": "Yes, students can use the washing machine or wash clothes by hand; it is self-service.",
    "common area": "Yes, there are common areas for students to study or relax.",
    "mess": "The hostel has a mess that provides meals to students.",
    "gym": "Yes, gym and sports facilities are available for students.",
    "library": "Yes, students can use the hostel library and computer lab.",
    
    # Rules & Safety
    "rules": "Students must strictly follow the hostel rules and guidelines available on the website.",
    "security": "The hostel is highly secure, with attendance twice daily and 24/7 surveillance . Wardens and and securities are availabe 24/7.",
    "invite": "No, visitors are allowed only in the visitor hall, not in student rooms.",
    "leave": "Apply through the Hostel Management System with the proper leave form signed by the faculty.",
    "maintenance": "Report any maintenance issues in the complaint notebook or contact the warden directly.",
    "first-aid": "Yes, doctors are available in the hostel and Sri Ramakrishna Hospital is 50 meters away for emergencies.",
    "committee": "Both hostel committees and student representatives are available to address student concerns.",
    "extra facility": "Rooms come with 3 fans; additional facilities like AC or refrigerator are not allowed.",
    "complaints": "Complaints or suggestions are handled with utmost priority.",
    "cultural": "Yes, common rooms are available for cultural or extracurricular activities.",
    "id card": "No, hostel ID or access cards are not provided.students should punch bio-metric device before leaving and after entering the hostel",
    "cleanliness": "Housekeeping is done three times daily to maintain a clean and hygienic environment.",
    "visitor": "Parents or guardians must have a visitor card to ensure safety during visits.",
    
    # Address / Location
    "address": "The Sri Ramakrishna Ne Ladies Hostel is located at 2XGH+QJR, Dharani Nagar, Kamadhenu Nagar, Avarampalayam, Illango Nagar, Coimbatore, Tamil Nadu 641006. It is a secure and convenient location close to the college campus and local amenities.",
    "location": "The hostel is situated at 2XGH+QJR, Dharani Nagar, Kamadhenu Nagar, Avarampalayam, Illango Nagar, Coimbatore, Tamil Nadu 641006, providing easy access to the college and nearby facilities.",
    "faculties": "For any faculty-related queries, please contact the hostel management directly."
}

# Function to get bot response
def get_bot_response(user_input):
    user_input_lower = user_input.lower()
    for key in qa_dict:
        if key in user_input_lower:
            return qa_dict[key]
    return "Sorry, I couldn't understand. For further details visit the hostel website or contact the hostel directly."

# Display chat messages
for message in st.session_state['messages']:
    if message['role'] == 'user':
        st.markdown(
            f"<div style='text-align: right; background-color: #DCF8C6; padding: 10px; margin: 5px; border-radius: 10px; display:inline-block;'>{message['content']}</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div style='text-align: left; background-color: #EAEAEA; padding: 10px; margin: 5px; border-radius: 10px; display:inline-block;'>{message['content']}</div>",
            unsafe_allow_html=True
        )

# Input box fixed at bottom — pressing Enter sends message
def submit_message():
    if st.session_state.user_input:
        st.session_state['messages'].append({"role": "user", "content": st.session_state.user_input})
        bot_response = get_bot_response(st.session_state.user_input)
        st.session_state['messages'].append({"role": "bot", "content": bot_response})
        st.session_state.user_input = ""  # Clear input after sending

st.text_input("Type your message here...", key="user_input", on_change=submit_message)