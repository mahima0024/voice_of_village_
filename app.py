
from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector, os, uuid
from werkzeug.utils import secure_filename
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-before-deployment")
app.config["UPLOAD_FOLDER"] = "uploads"
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024
ALLOWED = {"png","jpg","jpeg","gif","webp","pdf","doc","docx","txt","mp3","wav","m4a","ogg","mp4","mov"}
DB = dict(host=os.getenv("DB_HOST","localhost"), user=os.getenv("DB_USER","root"),
          password=os.getenv("DB_PASSWORD",""), database=os.getenv("DB_NAME","voice_of_village"))

TEXT = {
"en":{"home":"Home","register":"Login / Register","complaint":"Voice Complaint","map":"Problem Map","services":"Service Finder","tracking":"Track Complaint","admin":"Admin Dashboard","vote":"Community Voting","info":"Awareness Centre","welcome":"Your village. Your voice. Better tomorrow.","tag":"A simple digital bridge between residents and local administration.","report":"Report a Problem","explore":"Explore village services","name":"Full name","mobile":"Mobile number","village":"Village name","save":"Register","description":"Describe the problem","category":"Category","location":"Location / landmark","submit":"Submit complaint","manual":"Enter location manually","gps":"Use my current location","latitude":"Latitude","longitude":"Longitude","status":"Status","id":"Complaint ID","pending":"Pending","processing":"Processing","resolved":"Resolved","search":"Search","call":"Call Now","announcement":"Announcements","record":"Speak in Tamil","start":"Start voice input","stop":"Stop","votes":"Votes","vote_now":"Vote","publish":"Publish announcement","title":"Title","message":"Message","issue":"Village issue","send":"Submit","service_area":"Service area","phone":"Phone","language":"Language","all":"All categories","water":"Water","road":"Road","garbage":"Garbage","streetlight":"Streetlight","electrician":"Electrician","plumber":"Plumber","tanker":"Water tanker","health":"Health & hygiene","safety":"Safety","schemes":"Government schemes","education":"Education","environment":"Environment","agriculture":"Agriculture tips","events":"Events","upload":"Attach photo / document / audio","admin_note":"Demo admin area: add authentication before public deployment."},
"ta":{"home":"முகப்பு","register":"பதிவு / உள்நுழை","complaint":"குரல் புகார்","map":"பிரச்சினை வரைபடம்","services":"சேவை தேடல்","tracking":"புகார் நிலை","admin":"நிர்வாக பலகை","vote":"மக்கள் வாக்கெடுப்பு","info":"விழிப்புணர்வு மையம்","welcome":"உங்கள் கிராமம். உங்கள் குரல். சிறந்த நாளை.","tag":"கிராம மக்களுக்கும் உள்ளாட்சி நிர்வாகத்திற்கும் டிஜிட்டல் இணைப்பு.","report":"பிரச்சினையை தெரிவிக்க","explore":"கிராம சேவைகளை காண்க","name":"முழுப் பெயர்","mobile":"கைபேசி எண்","village":"கிராமத்தின் பெயர்","save":"பதிவு செய்","description":"பிரச்சினையை விவரிக்கவும்","category":"வகை","location":"இடம் / அடையாளம்","submit":"புகாரை சமர்ப்பி","manual":"இடத்தை கைமுறையாக உள்ளிடு","gps":"எனது தற்போதைய இடம்","latitude":"அட்சரேகை","longitude":"தீர்க்கரேகை","status":"நிலை","id":"புகார் எண்","pending":"நிலுவையில்","processing":"செயல்பாட்டில்","resolved":"தீர்வு செய்யப்பட்டது","search":"தேடு","call":"அழைக்கவும்","announcement":"அறிவிப்புகள்","record":"தமிழில் பேசவும்","start":"குரல் உள்ளீட்டை தொடங்கு","stop":"நிறுத்து","votes":"வாக்குகள்","vote_now":"வாக்களி","publish":"அறிவிப்பை வெளியிடு","title":"தலைப்பு","message":"செய்தி","issue":"கிராமப் பிரச்சினை","send":"சமர்ப்பி","service_area":"சேவை பகுதி","phone":"தொலைபேசி","language":"மொழி","all":"அனைத்து வகைகள்","water":"குடிநீர்","road":"சாலை","garbage":"குப்பை","streetlight":"தெருவிளக்கு","electrician":"மின்பணியாளர்","plumber":"குழாய் பணியாளர்","tanker":"தண்ணீர் வண்டி","health":"உடல்நலம் மற்றும் சுகாதாரம்","safety":"பாதுகாப்பு","schemes":"அரசுத் திட்டங்கள்","education":"கல்வி","environment":"சுற்றுச்சூழல்","agriculture":"விவசாய குறிப்புகள்","events":"நிகழ்வுகள்","upload":"புகைப்படம் / ஆவணம் / ஒலி இணைக்கவும்","admin_note":"குறிப்பு: பொதுப் பயன்பாட்டிற்கு முன் நிர்வாக உள்நுழைவு பாதுகாப்பைச் சேர்க்கவும்."},
"hi":{"home":"होम","register":"लॉगिन / पंजीकरण","complaint":"आवाज़ शिकायत","map":"समस्या नक्शा","services":"सेवा खोजें","tracking":"शिकायत ट्रैक करें","admin":"एडमिन डैशबोर्ड","vote":"सामुदायिक मतदान","info":"जागरूकता केंद्र","welcome":"आपका गाँव। आपकी आवाज़। बेहतर कल।","tag":"निवासियों और स्थानीय प्रशासन के बीच डिजिटल सेतु।","report":"समस्या दर्ज करें","explore":"गाँव की सेवाएँ देखें","name":"पूरा नाम","mobile":"मोबाइल नंबर","village":"गाँव का नाम","save":"पंजीकरण करें","description":"समस्या का विवरण","category":"श्रेणी","location":"स्थान / पहचान","submit":"शिकायत भेजें","manual":"स्थान स्वयं दर्ज करें","gps":"मेरा वर्तमान स्थान","latitude":"अक्षांश","longitude":"देशांतर","status":"स्थिति","id":"शिकायत आईडी","pending":"लंबित","processing":"प्रक्रिया में","resolved":"हल हो गया","search":"खोजें","call":"कॉल करें","announcement":"घोषणाएँ","record":"तमिल में बोलें","start":"आवाज़ इनपुट शुरू करें","stop":"रोकें","votes":"वोट","vote_now":"वोट दें","publish":"घोषणा प्रकाशित करें","title":"शीर्षक","message":"संदेश","issue":"गाँव की समस्या","send":"जमा करें","service_area":"सेवा क्षेत्र","phone":"फ़ोन","language":"भाषा","all":"सभी श्रेणियाँ","water":"पानी","road":"सड़क","garbage":"कचरा","streetlight":"स्ट्रीट लाइट","electrician":"इलेक्ट्रीशियन","plumber":"प्लंबर","tanker":"पानी टैंकर","health":"स्वास्थ्य और स्वच्छता","safety":"सुरक्षा","schemes":"सरकारी योजनाएँ","education":"शिक्षा","environment":"पर्यावरण","agriculture":"कृषि सुझाव","events":"कार्यक्रम","upload":"फोटो / दस्तावेज़ / ऑडियो जोड़ें","admin_note":"नोट: सार्वजनिक उपयोग से पहले एडमिन लॉगिन सुरक्षा जोड़ें."}
}
def tr(k): return TEXT.get(session.get("lang","en"), TEXT["en"]).get(k,k)
@app.context_processor
def inject(): return {"t":tr,"lang":session.get("lang","en")}
def db():
    return mysql.connector.connect(**DB)
def query(sql, vals=(), fetch=False):
    c=db(); cur=c.cursor(dictionary=True); cur.execute(sql, vals)
    out=cur.fetchall() if fetch else cur.lastrowid
    c.commit(); cur.close(); c.close(); return out
@app.route("/lang/<code>")
def language(code):
    if code in TEXT: session["lang"]=code
    return redirect(request.referrer or url_for("home"))
@app.route("/")
def home():
    stats=query("SELECT COUNT(*) total, SUM(status='Pending') pending, SUM(status='Resolved') resolved FROM complaints",fetch=True)[0]
    return render_template("home.html",stats=stats)
@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        query("INSERT INTO residents(name,mobile,village) VALUES(%s,%s,%s)",(request.form["name"],request.form["mobile"],request.form["village"]))
        session["resident"]=request.form["name"]; flash("Registration saved.")
        return redirect(url_for("home"))
    return render_template("register.html")
@app.route("/complaint",methods=["GET","POST"])
def complaint():
    if request.method=="POST":
        f=request.files.get("attachment"); filename=""
        if f and f.filename:
            ext=f.filename.rsplit(".",1)[-1].lower()
            if ext in ALLOWED:
                filename=secure_filename(str(uuid.uuid4())+"_"+f.filename); f.save(os.path.join(app.config["UPLOAD_FOLDER"],filename))
        cid="VOV-"+uuid.uuid4().hex[:8].upper()
        query("""INSERT INTO complaints(complaint_id,resident,category,description,location,latitude,longitude,attachment)
                 VALUES(%s,%s,%s,%s,%s,%s,%s,%s)""",(cid,session.get("resident","Village Resident"),request.form["category"],request.form["description"],request.form.get("location",""),request.form.get("latitude") or None,request.form.get("longitude") or None,filename))
        return render_template("submitted.html",cid=cid)
    return render_template("complaint.html")
@app.route("/map")
def problem_map():
    items=query("SELECT complaint_id,category,description,location,latitude,longitude,status FROM complaints WHERE latitude IS NOT NULL AND longitude IS NOT NULL",fetch=True)
    return render_template("map.html",items=items)
@app.route("/services")
def services():
    providers=[("Kumar Electricals","Electrician","9876543210","Main Road"),("Village Plumbing Service","Plumber","9876543211","Bus Stand Area"),("Sri Amman Water Supply","Water tanker","9876543212","All village areas")]
    return render_template("services.html",providers=providers)
@app.route("/tracking",methods=["GET","POST"])
def tracking():
    item=None
    if request.method=="POST": item=query("SELECT * FROM complaints WHERE complaint_id=%s",(request.form["complaint_id"].strip(),),True); item=item[0] if item else None
    return render_template("tracking.html",item=item)
@app.route("/admin",methods=["GET","POST"])
def admin():
    if request.method=="POST":
        if "status_id" in request.form: query("UPDATE complaints SET status=%s WHERE complaint_id=%s",(request.form["status"],request.form["status_id"]))
        else: query("INSERT INTO announcements(title,message,event_date) VALUES(%s,%s,%s)",(request.form["title"],request.form["message"],request.form.get("event_date") or None))
    items=query("SELECT * FROM complaints ORDER BY created_at DESC",fetch=True)
    stats=query("SELECT COUNT(*) total, SUM(status='Pending') pending, SUM(status='Processing') processing, SUM(status='Resolved') resolved FROM complaints",fetch=True)[0]
    news=query("SELECT * FROM announcements ORDER BY created_at DESC",fetch=True)
    return render_template("admin.html",items=items,stats=stats,news=news)
@app.route("/vote",methods=["GET","POST"])
def vote():
    if request.method=="POST": query("UPDATE polls SET votes=votes+1 WHERE id=%s",(request.form["poll_id"],))
    polls=query("SELECT * FROM polls ORDER BY votes DESC",fetch=True)
    return render_template("vote.html",polls=polls)
@app.route("/info")
def info():
    news=query("SELECT * FROM announcements ORDER BY created_at DESC",fetch=True)
    return render_template("info.html",news=news)
if __name__=="__main__": app.run(host="127.0.0.1",port=5000,debug=False)
