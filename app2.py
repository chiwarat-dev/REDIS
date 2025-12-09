from flask import Flask, request, render_template, redirect, url_for 
 
app = Flask(__name__, template_folder='templates') 
 
# Route สำหรับหน้าแรกที่จะรีไดเร็กต์ไปที่ /login 
@app.route('/') 
def index(): 
    return redirect(url_for('login'))  # รีไดเร็กต์ไปที่ /login 
 
# Route สำหรับหน้า Login 
@app.route('/login', methods=['GET', 'POST']) 
def login(): 
    if request.method == 'POST': 
        # ตรวจสอบข้อมูลที่ส่งจากฟอร์ม 
        username = request.form.get('username') 
        password = request.form.get('password') 
         
        if username == 'admin' and password == 'password': 
            print("Redirecting to home...") 
            return redirect(url_for('home'))  # รีไดเร็กต์ไปหน้า home 
        else: 
            error_message = "Invalid credentials" 
            return render_template('login.html', error_message=error_message) 
     
    return render_template('login.html') 
 
# Route สำหรับหน้า Home 
@app.route('/home') 
def home(): 
    print("Home page accessed") 
    return render_template('home.html')  # โหลดเทมเพลต home.html 
 
if __name__ == '__main__': 
    app.run(debug=True, port=5001)  # ตั้งค่าให้ทำงานที่พอร์ต 5001