import streamlit as st
import requests



BASE_URL = "https://library-be-lake.vercel.app/"

st.set_page_config(page_title="Library Management", layout="centered")
st.title("📚 Library Management System")


menu = st.sidebar.selectbox(
    "Menu",
    [
        "View Books",
        "Add Book",
        "Issue Book",
        "View Transactions",
        "update transactions,"
        "Return Book"
    ]
)


# VIEW BOOKS

if menu == "View Books":
    st.header("📚 Available Books")

    res = requests.get(f"{BASE_URL}/books")
    if res.status_code == 200:
        books = res.json()
        if books:
            st.table(books)
        else:
            st.info("No books available")
    else:
        st.error("Failed to fetch books")


# ADD BOOK

elif menu == "Add Book":
    st.header("➕ Add New Book")

    book_name = st.text_input("Book Name")

    if st.button("Add Book"):
        if book_name:
            
            res = requests.post(f"{BASE_URL}/books", json={"book_name":book_name})

            if res.status_code == 200:
                st.success("Book added successfully")
            else:
                st.error("Failed to add book")
        else:
            st.warning("Enter book name")


# ISSUE BOOK

elif menu == "Issue Book":
    st.header("📕 Issue Book")

    # Fetch books
    books = requests.get(f"{BASE_URL}/books").json()
    
    if not books:
        st.info("no books available")
    else:
        
       book_map = {f"{b['id']} - {b['book_name']}": b["id"] for b in books}

    selected_book = st.selectbox("Select Book", book_map.keys())
    student_id = st.number_input("Student ID", min_value=1, step=1)
    # issued_date = st.date_input("Issued Date", date.today())

    if st.button("Issue Book"):
        book_id = book_map[selected_book]
        
           
        res = requests.post(f"{BASE_URL}/transactions/issue?book_id={book_id}&student_id={student_id}")

        if res.status_code == 200:
            st.success("Book issued successfully")
        else:
            st.error("Failed to issue book")


# VIEW TRANSACTIONS

elif menu == "View Transactions":
    st.header("📘 Book Transactions")

    res = requests.get(f"{BASE_URL}/transactions")
    if res.status_code == 200:
        transactions = res.json()
        if transactions:
            st.table(transactions)
        else:
            st.info("No transactions found")
    else:
        st.error("Failed to fetch transactions")


# Return BOOK

elif menu == "Update Transaction":
    st.header("✏️ Update Transaction")

    transactions = requests.get(f"{BASE_URL}/transactions").json()

    if not transactions:
        st.info("No transactions available")
    else:
        tx_map = {
            f"Book ID {t['book_id']} | Student {t['student_id']}": t
            for t in transactions
        }

        selected_tx = st.selectbox("Select Transaction", tx_map.keys())
        new_student_id = st.number_input("New Student ID", min_value=1, step=1)

        if st.button("Update"):
            tx = tx_map[selected_tx]

            res = requests.put(
                f"{BASE_URL}/transactions/issue?book_id={tx['book_id']}&student_id={new_student_id}"
            )

            if res.status_code == 200:
                st.success("Transaction updated successfully")
            else:
                st.error("Update failed")