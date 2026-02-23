# 🍼 The "Explain It Like I'm Five" Guide to Running This Project

Welcome! If you have no idea what "Python", "Node", or "Code" means, you are in the right place. Follow these exact steps, one by one, like a recipe for baking a cake. 

---

## 🛠️ Phase 1: Installing the Tools You Need

Your computer needs three free, safe tools to understand this project. Let's install them first.

### 1. Install Python (The Brain Language)
Think of Python as the engine of a car. The project needs it to think.
1. Go to this website in your browser: [python.org/downloads](https://www.python.org/downloads/)
2. Click the big yellow button that says **Download Python**.
3. Once it downloads, click on the file to open it.
4. 🛑 **SUPER IMPORTANT:** On the very first screen that pops up, look at the very bottom. There is a small empty checkbox that says **"Add python.exe to PATH"**. **YOU MUST CHECK THIS BOX!** Make sure it has a checkmark. If you forget this, nothing will work!
5. After making sure that box is checked, click **"Install Now"** at the top. Wait for the green loading bar to finish and click **Close**.

### 2. Install Node.js (The Face Builder)
Think of Node as the paint and buttons for the website.
1. Go to this website: [nodejs.org](https://nodejs.org/)
2. Click the big green button that says **"LTS (Recommended For Most Users)"**.
3. Once it downloads, open the file. 
4. This one is super easy. Just keep clicking **"Next"**, check **"I accept"**, and keep clicking **"Next"** and then **"Install"** until it is completely finished. You don't need to change any settings at all. Click **Finish**.

### 3. Install MongoDB (The Filing Cabinet)
This is where all the student data and exam answers are saved.
1. Go to this website: [MongoDB Download Center](https://www.mongodb.com/try/download/community)
2. Scroll down a little bit to the middle of the page and click the green **"Download"** button.
3. Open the downloaded file and click **"Next"**.
4. Check the box to accept the terms and click **"Next"**.
5. Click the big button that says **"Complete"**.
6. On the next screen, just make sure the box that says **"Install MongoDB as a Service"** is checked (it usually is by default). Click **"Next"**.
7. Click **"Install"**. Wait for it to finish.
8. *(Note: It might automatically pop open a program called "MongoDB Compass" when it's done. You don't need it right now—just click the X to close it!)*

**🎉 AWESOME! You installed everything. Now restart your computer just to be totally safe.**

---

## 📂 Phase 2: Putting the Project in the Right Place

1. You should have a folder containing all the project files (the one you probably downloaded or got on a USB drive).
2. Move this entire folder so it is very easy to find. 
3. Open your "File Explorer" (the yellow folder icon on your computer).
4. Go to your `D:\` drive or `C:\` drive. 
5. Put the project folder there. For the rest of this guide, we will pretend you put it in a folder located exactly at `D:\ProjectsD\blind_Exam`. 
   *(If you put it somewhere else, like `C:\blind_Exam`, just remember to swap that in the steps below).*

---

## 🚀 Phase 3: Waking Up the Project

Now we are going to type some magic words into the computer to turn the project on. Don't worry, you aren't hacking anything! Just copy exactly what is written below, letter by letter.

### Waking up the "Backend" (The Brain)
1. Press the **Windows Key** on your keyboard (the key with the 4 little squares, next to the Alt key).
2. Type the letters `cmd` and press **Enter**. A small black box will pop up. This is called the Command Prompt.
3. In that black box, type exactly this and press the **Enter** key:
   ```text
   cd D:\ProjectsD\blind_Exam\backend
   ```
4. Now type this and press **Enter** (this creates a safe little bubble for your project):
   ```text
   python -m venv venv
   ```
   *(Wait a few seconds until you can type again).*
5. Now type this and press **Enter** (this enters the bubble. You will see `(venv)` appear on the left side):
   ```text
   venv\Scripts\activate
   ```
6. Type this and press **Enter** (this downloads all the required AI tracking parts. It will look like a ton of matrix scrolling text. Let it run completely—it might take 5 whole minutes! Don't touch it until it stops):
   ```text
   pip install -r requirements.txt
   ```
7. Once the scrolling text stops entirely, type this and press **Enter** (this creates the first teacher account):
   ```text
   python init_admin.py
   ```
8. Finally, type this and press **Enter** to turn the brain on:
   ```text
   python app.py
   ```
   You will see some text saying `* Running on http://127.0.0.1:5000`. 
   **🛑 DO NOT CLOSE THIS BLACK WINDOW!** Just click the little minus (-) sign at the top right to hide it.

### Waking up the "Frontend" (The Face)
1. Leave the first black window alone. Press the **Windows Key** again, type `cmd` again, and press **Enter** to open a **SECOND** completely new black window.
2. In the new black box, type this and press **Enter**:
   ```text
   cd D:\ProjectsD\blind_Exam\frontend
   ```
3. Type this and press **Enter** (this downloads the colors and buttons. It will take a minute or two):
   ```text
   npm install
   ```
4. Once it is finished downloading, type this and press **Enter** to turn the face on:
   ```text
   npm run dev
   ```
   You will see text saying `Local: http://localhost:5175` (or maybe a slightly different number like 5173). 
   **🛑 DO NOT CLOSE THIS BLACK WINDOW EITHER!** Just hide it using the minus (-) sign.

---

## 🎉 Phase 4: You Did It! Time to Use It!

Everything is running perfectly! Let's actually look at the website.

1. Open your internet browser (like Google Chrome or Microsoft Edge).
2. At the very top, in the long white bar where you normally type www.google.com, delete everything and type exactly this:
   ```text
   http://localhost:5175
   ```
   *(If the second black window showed a different number, like 5173, use that instead!)*
3. Press **Enter**. 

**Congratulations! You are officially a hacker.** The website should now be open! 

### 👨‍🏫 How to Login as the Teacher/Admin:
- Go to `http://localhost:5175/admin/login`
- **Username:** `admin`
- **Password:** `admin123`

### 😴 When You Are Done For The Day:
When you want to stop using the project, just open those two black windows you hid, and click the red "X" in the top right corner of both of them. That turns everything off safely.

### ☀️ Tomorrow, When You Want To Use It Again:
You **DO NOT** need to reinstall Python, Node, or MongoDB ever again! You did the hard part. 
Tomorrow, all you have to do is repeat **Phase 3** (Waking Up The Project). That's it!
