from flask import Flask, render_template_string, request, jsonify, send_file
import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from datetime import datetime
import uuid

app = Flask(__name__)

# ================= MODULES =================
modules = {
    "python": {
        "easy":[{"title":"Intro","url":"https://www.youtube.com/embed/_uQrJ0TkZlc"},
                {"title":"Variables","url":"https://www.youtube.com/embed/kqtD5dpn9C8"},
                {"title":"Loops","url":"https://www.youtube.com/embed/6iF8Xb7Z3wQ"}],
        "medium":[{"title":"Functions","url":"https://www.youtube.com/embed/9Os0o3wzS_I"},
                  {"title":"OOP","url":"https://www.youtube.com/embed/Ej_02ICOIgs"},
                  {"title":"Classes","url":"https://www.youtube.com/embed/JeznW_7DlB0"}],
        "hard":[{"title":"Flask","url":"https://www.youtube.com/embed/Z1RJmh_OqeA"},
                {"title":"API","url":"https://www.youtube.com/embed/GMppyAPbLYk"},
                {"title":"Project","url":"https://www.youtube.com/embed/kng-mJJby8g"}]
    },
    "ml": {
        "easy":[{"title":"Intro","url":"https://www.youtube.com/embed/GwIo3gDZCVQ"},
                {"title":"Supervised","url":"https://www.youtube.com/embed/0Lt9w-BxKFQ"},
                {"title":"Unsupervised","url":"https://www.youtube.com/embed/EuBBz3bI-aA"}],
        "medium":[{"title":"Regression","url":"https://www.youtube.com/embed/zM4VZR0px8E"},
                  {"title":"Classification","url":"https://www.youtube.com/embed/4qJaSmvhxi8"},
                  {"title":"KNN","url":"https://www.youtube.com/embed/4HKqjENq9OU"}],
        "hard":[{"title":"Random Forest","url":"https://www.youtube.com/embed/J4Wdy0Wc_xQ"},
                {"title":"SVM","url":"https://www.youtube.com/embed/efR1C6CvhmE"},
                {"title":"XGBoost","url":"https://www.youtube.com/embed/8b1JEDvenQU"}]
    },
    "dl": {
        "easy":[{"title":"DL Intro","url":"https://www.youtube.com/embed/aircAruvnKk"},
                {"title":"Neuron","url":"https://www.youtube.com/embed/IHZwWFHWa-w"},
                {"title":"Activation","url":"https://www.youtube.com/embed/XW2p1uE5V8k"}],
        "medium":[{"title":"CNN","url":"https://www.youtube.com/embed/YRhxdVk_sIs"},
                  {"title":"RNN","url":"https://www.youtube.com/embed/UNmqTiOnRfg"},
                  {"title":"LSTM","url":"https://www.youtube.com/embed/YCzL96nL7j0"}],
        "hard":[{"title":"Transformers","url":"https://www.youtube.com/embed/TQQlZhbC5ps"},
                {"title":"GAN","url":"https://www.youtube.com/embed/Sw9r8CL98N0"},
                {"title":"BERT","url":"https://www.youtube.com/embed/xI0HHN5XKDo"}]
    }
}

# ================= QUIZ =================
quiz_data = {

"python":{
"easy":[
{"q":"What is Python mainly used for?","options":["Web, AI, Data Science","Only gaming","Only OS","None"]},
{"q":"Which symbol is used for comments in Python?","options":["#","//","--","/*"]},
{"q":"Which data type is used for text?","options":["str","int","float","bool"]},
{"q":"Which keyword defines a function?","options":["def","func","function","define"]},
{"q":"Which loop is used to iterate?","options":["for","if","def","class"]},
{"q":"Which symbol is used for addition?","options":["+","-","*","/"]},
{"q":"List is represented by?","options":["[]","{}","()","<>"]},
{"q":"Which function prints output?","options":["print()","echo()","show()","log()"]},
{"q":"Indentation is used for?","options":["Code blocks","Looping","Errors","None"]},
{"q":"Python is which type of language?","options":["High-level","Low-level","Assembly","None"]}
],

"medium":[
{"q":"OOP stands for?","options":["Object Oriented Programming","Object Only Program","None","Loop"]},
{"q":"Class is?","options":["Blueprint","Instance","Loop","None"]},
{"q":"Object is?","options":["Instance","Blueprint","Loop","None"]},
{"q":"Inheritance means?","options":["Code reuse","Loop","Error","None"]},
{"q":"Encapsulation means?","options":["Data hiding","Loop","Error","None"]},
{"q":"Exception handling keyword?","options":["try","for","if","def"]},
{"q":"Lambda is?","options":["Anonymous function","Loop","Error","None"]},
{"q":"Module is?","options":["File","Loop","Error","None"]},
{"q":"Polymorphism means?","options":["Many forms","Loop","Error","None"]},
{"q":"Floor division operator?","options":["//","/","%","+"]}
],

"hard":[
{"q":"Flask is?","options":["Web framework","Game","OS","None"]},
{"q":"API stands for?","options":["Application Programming Interface","Loop","Error","None"]},
{"q":"JSON is?","options":["Data format","Loop","Error","None"]},
{"q":"Decorator is used to?","options":["Modify function","Loop","Error","None"]},
{"q":"Generator uses?","options":["yield","return","break","pass"]},
{"q":"pip is?","options":["Package manager","Loop","Error","None"]},
{"q":"Virtual environment?","options":["Isolated setup","Loop","Error","None"]},
{"q":"REST is?","options":["Architecture","Loop","Error","None"]},
{"q":"Threading allows?","options":["Parallel tasks","Loop","Error","None"]},
{"q":"GIL stands for?","options":["Global Interpreter Lock","Loop","Error","None"]}
]
},

"ml":{
"easy":[
{"q":"ML stands for?","options":["Machine Learning","Manual Learning","Math Logic","None"]},
{"q":"Dataset is?","options":["Collection of data","Loop","Error","None"]},
{"q":"Feature means?","options":["Input","Output","Loop","None"]},
{"q":"Label means?","options":["Target output","Input","Loop","None"]},
{"q":"Regression is used for?","options":["Prediction","Loop","Error","None"]},
{"q":"Classification is used for?","options":["Category","Loop","Error","None"]},
{"q":"Supervised learning uses?","options":["Labels","No labels","Loop","None"]},
{"q":"Unsupervised learning uses?","options":["No labels","Labels","Loop","None"]},
{"q":"Overfitting means?","options":["Too complex model","Simple model","None","Loop"]},
{"q":"Underfitting means?","options":["Too simple model","Complex model","None","Loop"]}
],

"medium":[
{"q":"Gradient descent is?","options":["Optimization algorithm","Loop","Error","None"]},
{"q":"Bias means?","options":["Error","Loop","None","Data"]},
{"q":"Variance means?","options":["Sensitivity","Loop","None","Data"]},
{"q":"PCA is used for?","options":["Dimensionality reduction","Loop","Error","None"]},
{"q":"Precision formula?","options":["TP/(TP+FP)","TP/(TP+FN)","None","Loop"]},
{"q":"Recall formula?","options":["TP/(TP+FN)","TP/(TP+FP)","None","Loop"]},
{"q":"Confusion matrix is?","options":["Evaluation tool","Loop","Error","None"]},
{"q":"Scaling means?","options":["Normalize data","Loop","Error","None"]},
{"q":"Cross-validation?","options":["Evaluation method","Loop","Error","None"]},
{"q":"Activation function does?","options":["Adds non-linearity","Loop","Error","None"]}
],

"hard":[
{"q":"Random Forest is?","options":["Ensemble model","Single tree","Loop","None"]},
{"q":"SVM uses?","options":["Hyperplane","Tree","Loop","None"]},
{"q":"KNN stands for?","options":["K Nearest Neighbors","Loop","Error","None"]},
{"q":"Bagging means?","options":["Bootstrap sampling","Loop","Error","None"]},
{"q":"Boosting means?","options":["Sequential learning","Loop","Error","None"]},
{"q":"Regularization prevents?","options":["Overfitting","Loop","Error","None"]},
{"q":"L1 is?","options":["Lasso","Ridge","None","Loop"]},
{"q":"L2 is?","options":["Ridge","Lasso","None","Loop"]},
{"q":"Clustering means?","options":["Grouping","Loop","Error","None"]},
{"q":"Silhouette score measures?","options":["Clustering quality","Accuracy","None","Loop"]}
]
},

"dl":{
"easy":[
{"q":"DL stands for?","options":["Deep Learning","Data Logic","None","Loop"]},
{"q":"Neuron is?","options":["Basic unit","Loop","Error","None"]},
{"q":"Layer is?","options":["Group of neurons","Loop","Error","None"]},
{"q":"Activation function?","options":["Adds non-linearity","Loop","Error","None"]},
{"q":"Loss function measures?","options":["Error","Loop","Error","None"]},
{"q":"Optimizer does?","options":["Update weights","Loop","Error","None"]},
{"q":"CNN used for?","options":["Images","Text","Loop","None"]},
{"q":"RNN used for?","options":["Sequence","Images","Loop","None"]},
{"q":"Epoch means?","options":["Training cycle","Loop","Error","None"]},
{"q":"Model is?","options":["Algorithm","Loop","Error","None"]}
],

"medium":[
{"q":"Dropout prevents?","options":["Overfitting","Loop","Error","None"]},
{"q":"Batch normalization?","options":["Normalize","Loop","Error","None"]},
{"q":"Pooling is?","options":["Downsampling","Loop","Error","None"]},
{"q":"Softmax used for?","options":["Classification","Loop","Error","None"]},
{"q":"Backpropagation does?","options":["Update weights","Loop","Error","None"]},
{"q":"ReLU is?","options":["Activation","Loop","Error","None"]},
{"q":"Adam is?","options":["Optimizer","Loop","Error","None"]},
{"q":"Vanishing gradient?","options":["Small gradient","Loop","Error","None"]},
{"q":"Exploding gradient?","options":["Large gradient","Loop","Error","None"]},
{"q":"Overfitting means?","options":["Too complex","Loop","Error","None"]}
],

"hard":[
{"q":"Transformer is?","options":["Model","Loop","Error","None"]},
{"q":"GAN is?","options":["Generative model","Loop","Error","None"]},
{"q":"Autoencoder used for?","options":["Compression","Loop","Error","None"]},
{"q":"LSTM is?","options":["Sequence model","Loop","Error","None"]},
{"q":"GRU is?","options":["Gated unit","Loop","Error","None"]},
{"q":"Attention mechanism?","options":["Focus","Loop","Error","None"]},
{"q":"CNN structure?","options":["Conv-Pool-FC","Loop","Error","None"]},
{"q":"Softmax output range?","options":["0-1","-1 to 1","None","Loop"]},
{"q":"Dropout typical value?","options":["0.5","1","0","None"]},
{"q":"BERT is?","options":["NLP model","Loop","Error","None"]}
]
}
}

# ================= UI =================
html = """
<!DOCTYPE html>
<html>
<head>
<title>AI Learning</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
<style>
body{background:linear-gradient(to right,#667eea,#764ba2);color:white;}
.card{border-radius:15px;color:black;}
</style>
</head>

<body>
<div class="container mt-5">

<div id="loginDiv" class="card p-4 text-center">
<h3>Login</h3>
<input id="u" class="form-control mb-2" placeholder="Username">
<input id="p" type="password" class="form-control mb-2" placeholder="Password">
<button class="btn btn-primary" onclick="login()">Login</button>
</div>

<div id="dash" style="display:none;">
<h3>Welcome <span id="user"></span></h3>

<button class="btn btn-success" onclick="selectCourse('python')">Python</button>
<button class="btn btn-warning" onclick="selectCourse('ml')">ML</button>
<button class="btn btn-danger" onclick="selectCourse('dl')">DL</button>

<br><br>
<button class="btn btn-dark" onclick="startQuiz()">Start Quiz</button>

<div id="quiz"></div>
<div id="videos"></div>

<div id="cert" style="display:none;">
<button class="btn btn-primary" onclick="downloadCert()">Download Certificate</button>
</div>
</div>

</div>

<script>
let course=null,level="easy",userName="";

function login(){
fetch('/login',{method:'POST',headers:{'Content-Type':'application/json'},
body:JSON.stringify({username:u.value,password:p.value})})
.then(r=>r.json()).then(d=>{
if(d.status=="success"){
loginDiv.style.display="none";
dash.style.display="block";
user.innerText=d.user.username;
userName=d.user.username;
}else alert("Invalid login");
});
}

function selectCourse(c){course=c;level="easy";}

async function startQuiz(){
let res=await fetch(`/get_quiz/${course}/${level}`);
let q=await res.json();

let html="";
q.forEach((e,i)=>{
html+=`<div class='card p-2 m-2'><b>${i+1}. ${e.q}</b><br>`;
e.options.forEach(o=>{
html+=`<input type='radio'> ${o}<br>`;
});
html+="</div>";
});
html+=`<button onclick='submitQuiz()'>Submit</button>`;
quiz.innerHTML=html;
}

async function submitQuiz(){
let res=await fetch('/submit_quiz',{method:'POST',
headers:{'Content-Type':'application/json'},
body:JSON.stringify({course,level})});

let data=await res.json();

let html="";
data.modules.forEach(v=>{
html+=`<iframe width="300" height="200" src="${v.url}"></iframe>`;
});
videos.innerHTML=html;

if(level=="easy") level="medium";
else if(level=="medium") level="hard";
else cert.style.display="block";
}

function downloadCert(){
window.location="/certificate?name="+userName+"&course="+course;
}
</script>

</body>
</html>
"""

# ================= ROUTES =================
@app.route('/')
def home():
    return render_template_string(html)

@app.route('/login', methods=['POST'])
def login_api():
    data = request.json
    return jsonify({"status":"success","user":{"username":data["username"]}})

@app.route('/get_quiz/<course>/<level>')
def get_quiz(course, level):
    return jsonify(quiz_data[course][level])

@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    data = request.json
    return jsonify({"modules": modules[data["course"]][data["level"]]})

# ================= CERTIFICATE =================
@app.route('/certificate')
def certificate():
    name = request.args.get("name", "User")
    course = request.args.get("course", "Course")

    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)

    width, height = letter

    # ✅ TEMPLATE IMAGE
    c.drawImage("static/certificate.png", 0, 0, width=width, height=height)

    # ✅ NAME
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(width/2, height - 300, name)

    # ✅ COURSE
    c.setFont("Helvetica-Bold", 22)
    c.drawCentredString(width/2, height - 355, course)

    # ✅ DATE
    date = datetime.now().strftime("%d %B %Y")
    c.setFont("Helvetica", 14)
    c.drawString(110, 115, date)

    # ✅ SIGNATURE TEXT
    c.drawString(width - 230, 115, "Authorized Signature")

    # ✅ CERTIFICATE ID
    cert_id = str(uuid.uuid4())[:8]
    c.setFont("Helvetica", 10)
    c.drawString(50, 50, f"Certificate ID: {cert_id}")

    c.save()
    buffer.seek(0)

    return send_file(buffer, as_attachment=True, download_name="certificate.pdf")

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)