from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask import send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
import io
import sqlite3
import json

app = Flask(__name__)
app.secret_key = "cinema_secret"


# ================= DATABASE =================

def get_db():
    conn = sqlite3.connect(
        "cinema.db",
        timeout=30,
        check_same_thread=False
    )

    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    conn = get_db()
    cur = conn.cursor()

    # ================= USERS =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        password TEXT
    )
    """)

    # ================= MOVIES =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS movies(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        genre TEXT,
        duration TEXT,
        rating REAL,
        certificate TEXT,
        img TEXT
    )
    """)

    # ================= BOOKINGS =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS bookings(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        movie_id INTEGER,
        showtime TEXT,
        seats TEXT,
        payment_method TEXT,
        booking_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # ================= MALLS =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS malls(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        city TEXT,
        lat REAL,
        lng REAL
    )
    """)

    # ================= THEATRES =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS theatres(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        movie_id INTEGER,
        mall_id INTEGER,
        theatre_name TEXT,
        branch TEXT,
        date TEXT,
        time TEXT
    )
    """)

    # ================= LOCKED SEATS =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS locked_seats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        movie_id INTEGER,
        seat TEXT,
        showtime TEXT,
        locked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # ================= SHOWS =================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS shows(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        theatre_id INTEGER,
        movie_id INTEGER,
        date TEXT,
        time TEXT
    )
    """)
  
    # =========================================================
    # INSERT MOVIES
    # =========================================================

    cur.execute("SELECT COUNT(*) FROM movies")

    if cur.fetchone()[0] == 0:
        movies_data = [
    # ================= ACTION =================
    ("Avengers Endgame","Action/Sci-Fi","3h 1m",9.2,"UA","https://m.media-amazon.com/images/I/81ExhpBEbHL.jpg"),
    ("Jawan","Action/Thriller","2h 49m",8.5,"UA","https://upload.wikimedia.org/wikipedia/en/3/39/Jawan_film_poster.jpg"),
    ("Pathaan","Action/Spy Thriller","2h 26m",8.0,"UA","https://upload.wikimedia.org/wikipedia/en/c/c3/Pathaan_film_poster.jpg"),
    ("KGF Chapter 2","Action/Crime","2h 48m",9.0,"UA","https://m.media-amazon.com/images/I/81n-pzWRKuL._AC_UY327_FMwebp_QL65_.jpg"),
    ("Pushpa 2","Action/Drama","2h 55m",8.9,"UA","https://m.media-amazon.com/images/I/71FnXdkalCL._AC_UY327_FMwebp_QL65_.jpg"),
    ("War","Action/Thriller","2h 34m",8.1,"UA","https://upload.wikimedia.org/wikipedia/en/6/6e/War_film_poster.jpg"),
    ("Tiger Zinda Hai","Action/Spy","2h 40m",8.0,"UA","https://m.media-amazon.com/images/I/81ZNwm2wD3L._AC_UY327_FMwebp_QL65_.jpg"),

    # ================= DRAMA =================
    ("12th Fail","Drama","2h 27m",9.1,"UA","https://upload.wikimedia.org/wikipedia/en/6/6c/12th_Fail_poster.jpg"),
    ("The Kashmir Files","Drama/History","2h 50m",8.3,"A","https://m.media-amazon.com/images/I/61qv8vtvArL._AC_UY327_FMwebp_QL65_.jpg"),
    ("Dangal","Drama/Sport","2h 41m",8.4,"UA","https://m.media-amazon.com/images/I/712b+yDoWVL._AC_UY327_FMwebp_QL65_.jpg "),
    ("Taare Zameen Par","Drama/Family","2h 42m",8.8,"UA","https://m.media-amazon.com/images/I/611JgDfdb7L._AC_UY327_FMwebp_QL65_.jpg"),
    ("3 Idiots","Drama/Comedy","2h 50m",9.0,"UA","https://m.media-amazon.com/images/I/61NSZeiNF3L._AC_UY327_FMwebp_QL65_.jpg"),

    # ================= CRIME =================
    ("Animal","Crime/Drama","3h 21m",8.2,"A","https://m.media-amazon.com/images/I/71qNm5BK0ML._AC_UY327_FMwebp_QL65_.jpg"),
    ("Drishyam 2","Crime/Thriller","2h 20m",8.8,"UA","https://m.media-amazon.com/images/I/91STiltuxdL._AC_UY327_FMwebp_QL65_.jpg"),
    ("Raman Raghav 2.0","Crime/Psychological","2h 10m",8.0,"A","https://m.media-amazon.com/images/I/81qYtRfMknL._AC_UY327_FMwebp_QL65_.jpg"),
    ("Gangs of Wasseypur","Crime/Action","5h 20m",8.7,"A","https://m.media-amazon.com/images/I/A1CBx9ffNxL._AC_UY327_FMwebp_QL65_.jpg"),
    ("Sacred Games","Crime/Thriller","2h 30m",8.6,"A","https://m.media-amazon.com/images/I/81GezIr6CkL._AC_UY327_FMwebp_QL65_.jpg"),

    # ================= THRILLER =================
    ("Kahaani","Thriller/Mystery","2h 3m",8.5,"UA","https://upload.wikimedia.org/wikipedia/en/4/4f/Kahaani_poster.jpg"),
    ("Andhadhun","Thriller/Comedy","2h 19m",8.7,"UA","https://upload.wikimedia.org/wikipedia/en/4/47/Andhadhun_poster.jpg"),
    ("War 2","Action/Thriller","2h 34m",8.1,"UA","https://upload.wikimedia.org/wikipedia/en/6/6e/War_film_poster.jpg"),
    ("Special 26","Thriller/Crime","2h 20m",8.3,"UA","https://m.media-amazon.com/images/I/81So+-LvodL._AC_UY327_FMwebp_QL65_.jpg"),
    ("Johnny Gaddaar","Thriller/Crime","2h 15m",8.0,"UA","https://m.media-amazon.com/images/I/81bOuHnIpEL._AC_UY327_FMwebp_QL65_.jpg"),

    # ================= SCI-FI =================
    ("Interstellar","Sci-Fi/Drama","2h 49m",9.0,"UA","https://m.media-amazon.com/images/I/61wXlG-PP7L._AC_UL480_FMwebp_QL65_.jpg"),
    ("Inception","Sci-Fi/Thriller","2h 28m",8.8,"UA","https://m.media-amazon.com/images/I/71thFiIUSpL._AC_UL480_FMwebp_QL65_.jpg"),
    ("Dune","Sci-Fi/Adventure","2h 35m",8.5,"UA","https://m.media-amazon.com/images/I/81haS5b+9dL._AC_UY327_FMwebp_QL65_.jpg"),

    # ================= COMEDY =================
    ("Stree","Horror/Comedy","2h 8m",8.0,"UA","https://upload.wikimedia.org/wikipedia/en/6/68/Stree_film_poster.jpg"),
    ("Housefull 3","Comedy","2h 25m",7.0,"UA","https://m.media-amazon.com/images/I/A11+5g9HUKL._AC_UY327_FMwebp_QL65_.jpg"),
    ("Golmaal Again","Comedy/Horror","2h 15m",7.8,"UA","https://m.media-amazon.com/images/I/61NSZeiNF3L._AC_UY327_FMwebp_QL65_.jpg")
]



        cur.executemany("""
            INSERT INTO movies(
                title,
                genre,
                duration,
                rating,
                certificate,
                img
            )
            VALUES(?,?,?,?,?,?)
        """, movies_data)

    # =========================================================
    # INSERT MALLS
    # =========================================================

    cur.execute("SELECT COUNT(*) FROM malls")

    if cur.fetchone()[0] == 0:

        malls_data = [

            # DELHI
            ("DLF Mall", "Delhi", 28.5672, 77.3210),
            ("PVR Plaza", "Delhi", 28.6328, 77.2197),
            ("Select City Walk", "Delhi", 28.5286, 77.2197),
            ("Vegas Mall", "Delhi", 28.5945, 77.0400),

            # MUMBAI
            ("Phoenix Mall", "Mumbai", 19.0860, 72.8890),
            ("R City Mall", "Mumbai", 19.0990, 72.9160),
            ("Infinity Mall", "Mumbai", 19.1410, 72.8340),

            # JAIPUR
            ("World Trade Park", "Jaipur", 26.8543, 75.8056),
            ("Vaishali Mall", "Jaipur", 26.9115, 75.7378),

            # BANGALORE
            ("Orion Mall", "Bangalore", 13.0116, 77.5550),
            ("Phoenix Marketcity", "Bangalore", 12.9975, 77.6964),

            # HYDERABAD
            ("Inorbit Mall", "Hyderabad", 17.4344, 78.3866),
            ("Forum Sujana Mall", "Hyderabad", 17.4849, 78.3889),

            # CHENNAI
            ("Express Avenue", "Chennai", 13.0604, 80.2642),
            ("Phoenix Marketcity Chennai", "Chennai", 12.9951, 80.2168),

            # KOLKATA
            ("South City Mall", "Kolkata", 22.5014, 88.3617),
            ("Quest Mall", "Kolkata", 22.5390, 88.3657),

            # PUNE
            ("Phoenix Marketcity Pune", "Pune", 18.5619, 73.9169),
            ("Seasons Mall", "Pune", 18.5196, 73.9320),

            # AHMEDABAD
            ("Ahmedabad One Mall", "Ahmedabad", 23.0395, 72.5293),
            ("Acropolis Mall", "Ahmedabad", 23.0274, 72.5062),

            # LUCKNOW
            ("Phoenix Palassio", "Lucknow", 26.7606, 80.9492),
            ("Fun Republic Mall", "Lucknow", 26.8467, 80.9462),

            # CHANDIGARH
            ("Elante Mall", "Chandigarh", 30.7050, 76.8013),
            ("DLF City Centre", "Chandigarh", 30.7333, 76.7794),

            # SURAT
            ("VR Surat", "Surat", 21.1702, 72.8311),
            ("RahulRaj Mall", "Surat", 21.1705, 72.7942),

            # INDORE
            ("Treasure Island Mall", "Indore", 22.7196, 75.8577),
            ("C21 Mall", "Indore", 22.7446, 75.8970)
        ]

        cur.executemany("""
            INSERT INTO malls(
                name,
                city,
                lat,
                lng
            )
            VALUES(?,?,?,?)
        """, malls_data)

    # =========================================================
    # INSERT THEATRES
    # =========================================================

    cur.execute("SELECT COUNT(*) FROM theatres")

    if cur.fetchone()[0] == 0:

        theatres_data = [

            # ================= DELHI =================
            (1, 1, "PVR Cinemas", "Saket", "2026-05-17", "10:00 AM"),
            (2, 2, "INOX", "Connaught Place", "2026-05-17", "1:00 PM"),
            (3, 3, "Cinepolis", "Select City Walk", "2026-05-17", "4:00 PM"),
            (4, 4, "PVR Vegas", "Dwarka", "2026-05-17", "7:00 PM"),

            # ================= MUMBAI =================
            (5, 5, "PVR Phoenix", "Kurla", "2026-05-17", "10:30 AM"),
            (6, 6, "INOX", "Ghatkopar", "2026-05-17", "1:30 PM"),
            (1, 7, "Cinepolis", "Andheri West", "2026-05-17", "5:00 PM"),

            # ================= JAIPUR =================
            (2, 8, "PVR Cinemas", "Malviya Nagar", "2026-05-17", "11:00 AM"),
            (3, 9, "INOX", "Vaishali", "2026-05-17", "3:00 PM"),

            # ================= BANGALORE =================
            (4, 10, "Cinepolis", "Rajajinagar", "2026-05-17", "2:30 PM"),
            (5, 11, "PVR Phoenix", "Whitefield", "2026-05-17", "6:00 PM"),

            # ================= HYDERABAD =================
            (6, 12, "AMB Cinemas", "Hitech City", "2026-05-17", "5:00 PM"),
            (1, 13, "PVR Sujana", "Kukatpally", "2026-05-17", "8:00 PM"),

            # ================= CHENNAI =================
            (2, 14, "PVR", "Royapettah", "2026-05-17", "9:00 AM"),
            (3, 15, "INOX", "Velachery", "2026-05-17", "12:00 PM"),

            # ================= KOLKATA =================
            (4, 16, "Cinepolis", "Jadavpur", "2026-05-17", "2:00 PM"),
            (5, 17, "PVR Quest", "Park Circus", "2026-05-17", "6:30 PM"),

            # ================= PUNE =================
            (6, 18, "INOX Phoenix", "Viman Nagar", "2026-05-17", "11:30 AM"),
            (1, 19, "Cinepolis", "Hadapsar", "2026-05-17", "4:30 PM"),

            # ================= AHMEDABAD =================
            (2, 20, "PVR Ahmedabad", "Vastrapur", "2026-05-17", "1:00 PM"),
            (3, 21, "INOX Acropolis", "Thaltej", "2026-05-17", "7:00 PM"),

            # ================= LUCKNOW =================
            (4, 22, "PVR Phoenix", "Gomti Nagar", "2026-05-17", "10:00 AM"),
            (5, 23, "INOX", "Hazratganj", "2026-05-17", "5:30 PM"),

            # ================= CHANDIGARH =================
            (6, 24, "PVR Elante", "Industrial Area", "2026-05-17", "12:30 PM"),
            (1, 25, "Cinepolis", "Sector 17", "2026-05-17", "8:30 PM"),

            # ================= SURAT =================
            (2, 26, "INOX VR", "Dumas Road", "2026-05-17", "2:00 PM"),
            (3, 27, "PVR RahulRaj", "Adajan", "2026-05-17", "6:00 PM"),

            # ================= INDORE =================
            (4, 28, "Cinepolis", "MG Road", "2026-05-17", "11:00 AM"),
            (5, 29, "INOX C21", "Vijay Nagar", "2026-05-17", "7:30 PM")
        ]

        cur.executemany("""
            INSERT INTO theatres(
                movie_id,
                mall_id,
                theatre_name,
                branch,
                date,
                time
            )
            VALUES(?,?,?,?,?,?)
        """, theatres_data)


    conn.commit()
    conn.close()



# =========================================================
# REGISTER
# =========================================================

@app.route("/register", methods=["POST"])
def register():

    name = request.form["name"]
    email = request.form["email"]
    password = request.form["password"]

    conn = get_db()

    conn.execute("""
        INSERT INTO users(name, email, password)
        VALUES (?, ?, ?)
    """, (name, email, password))

    conn.commit()
    conn.close()

    flash("Registration Successful! Please Login.")

    return redirect("/")

# =========================================================
# USER LOGIN
# =========================================================

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        conn = get_db()

        user = conn.execute("""
            SELECT *
            FROM users
            WHERE email=? AND password=?
        """, (email, password)).fetchone()

        conn.close()

        if user:

            session["user"] = {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"]
            }

            return redirect("/locations")

        else:

            flash("Invalid Email or Password")

            return redirect("/")

    return render_template("login.html")


# =========================================================
# ADMIN LOGIN
# =========================================================

@app.route("/admin_login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "1234":

            session["admin"] = username

            return redirect("/admin")

    return render_template("admin_login.html")


# =========================================================
# ADMIN DASHBOARD
# =========================================================

@app.route("/admin")
def admin():

    if "admin" not in session:

        return redirect("/admin_login")

    return render_template("admin_dashboard.html")


# =========================================================
# LOGOUT
# =========================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/admin_login")
       
# =========================================================
# SELECT SHOW
# =========================================================

@app.route("/select_show/<int:mall_id>", methods=["GET", "POST"])
def select_show(mall_id):

    theatre = request.args.get("theatre")
    branch = request.args.get("branch")

    # SAVE IN SESSION
    session["mall_id"] = mall_id
    session["theatre"] = theatre
    session["branch"] = branch

    # IF FORM SUBMITTED
    if request.method == "POST":

        selected_date = request.form.get("date")
        selected_time = request.form.get("time")

        # SAVE
        session["selected_date"] = selected_date
        session["selected_time"] = selected_time

        return redirect(url_for(
            "movies",
            mall_id=mall_id,
            date=selected_date,
            time=selected_time
        ))

    return render_template(
        "select_show.html",
        theatre=theatre,
        branch=branch
    )

# =========================================================
# LOCATIONS
# =========================================================

@app.route("/locations")
def locations():

    conn = get_db()

    cities = conn.execute("""
        SELECT DISTINCT city
        FROM malls
    """).fetchall()

    conn.close()

    return render_template(
        "locations.html",
        cities=cities
    )


# =========================================================
# MALLS
# =========================================================

@app.route("/malls/<city>")
def malls(city):

    conn = get_db()

    malls = conn.execute("""
        SELECT *
        FROM malls
        WHERE city=?
    """, (city,)).fetchall()

    conn.close()

    return render_template(
        "malls.html",
        malls=malls,
        city=city
    )

# =========================================================
# BRANCHES
# =========================================================

@app.route("/branches/<int:mall_id>")
def branches(mall_id):

    conn = get_db()

    theatres = conn.execute("""
        SELECT theatre_name, branch
        FROM theatres
        WHERE mall_id=?
    """, (mall_id,)).fetchall()

    conn.close()

    return render_template(
        "branches.html",
        theatres=theatres,
        mall_id=mall_id
    )



# =========================================================
# MANAGE MOVIES
# =========================================================

@app.route('/manage_movies')
def manage_movies():

    conn = sqlite3.connect('cinema.db')
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    movies = cursor.execute("""
        SELECT *
        FROM movies
    """).fetchall()

    conn.close()

    return render_template(
        'manage_movies.html',
        movies=movies
    )

# =========================================================
# ADD MOVIE
# =========================================================

@app.route('/add_movie', methods=['POST'])
def add_movie():

    title = request.form['movie_name']
    genre = request.form['genre']
    duration = request.form['duration']
    img = request.form['poster']

    conn = sqlite3.connect('cinema.db')
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO movies(
            title,
            genre,
            duration,
            rating,
            certificate,
            img
        )
        VALUES(?,?,?,?,?,?)
    """, (
        title,
        genre,
        duration,
        8.5,
        "UA",
        img
    ))

    conn.commit()
    conn.close()

    return redirect('/manage_movies')


# =========================================================
# DELETE MOVIE
# =========================================================

@app.route('/delete_movie/<int:id>')
def delete_movie(id):

    conn = sqlite3.connect('cinema.db')
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM movies WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/manage_movies')


# =========================================================
# MOVIES
# =========================================================

import random

@app.route("/movies/<int:mall_id>")
def movies(mall_id):

    selected_date = session.get("date")
    selected_time = session.get("time")

    conn = get_db()

    movies = conn.execute("""
        SELECT *
        FROM movies
    """).fetchall()

    movies = list(movies)

    # =========================
    # GENRE FILTER
    # =========================

    if selected_time:

        time = selected_time.upper()

        if "AM" in time:
            allowed_genres = ["Drama", "Crime"]

        else:
            allowed_genres = ["Action", "Thriller"]

        filtered = [

            m for m in movies

            if "genre" in m.keys()

            and any(
                g.lower() in m["genre"].lower()
                for g in allowed_genres
            )
        ]

        if filtered:
            movies = filtered

    # =========================
    # RANDOM MOVIES
    # =========================

    if selected_date:

        seed = sum(ord(c) for c in selected_date)

        random.seed(seed)

    random.shuffle(movies)

    conn.close()

    return render_template(
        "movies.html",
        movies=movies,
        mall_id=mall_id,
        theatre=session.get("theatre"),
        selected_date=selected_date,
        selected_time=selected_time
    )


# =========================================================
# SEATS
# =========================================================

@app.route("/seats/<int:movie_id>")
def seats(movie_id):

    conn = get_db()

    movie = conn.execute("""
        SELECT *
        FROM movies
        WHERE id=?
    """, (movie_id,)).fetchone()

    conn.close()

    return render_template(
        "seats.html",
        movie=movie
    )


# =========================================================
# LOCK SEAT
# =========================================================

@app.route("/lock_seat", methods=["POST"])
def lock_seat():

    data = request.get_json()

    movie_id = data.get("movie_id")
    seat = data.get("seat")
    time = data.get("time")

    conn = get_db()

    existing = conn.execute("""
        SELECT *
        FROM locked_seats
        WHERE movie_id=? AND seat=? AND showtime=?
    """, (movie_id, seat, time)).fetchone()

    if existing:

        conn.close()

        return {"status": "failed"}

    conn.execute("""
        INSERT INTO locked_seats(
            movie_id,
            seat,
            showtime
        )
        VALUES(?,?,?)
    """, (movie_id, seat, time))

    conn.commit()
    conn.close()

    return {"status": "success"}


# =========================================================
# PAYMENT
# =========================================================

@app.route("/payment", methods=["GET", "POST"])
def payment():

    if "user" not in session:
        return redirect("/")

    mall_id = request.args.get("mall_id", 1)

    return render_template(
        "payment.html",
        mall_id=mall_id
    )

# =========================================================
# SAVE BOOKING
# =========================================================

@app.route("/save_booking", methods=["POST"])
def save_booking():

    if "user" not in session:
        return {"status": "error"}

    data = request.get_json()

    movie_id = data.get("movie_id")
    seats = ",".join(data.get("seats", []))
    showtime = data.get("showtime", "")
    payment_method = data.get("payment_method", "UPI")

    conn = get_db()

    conn.execute("""
        INSERT INTO bookings(
            user_id,
            movie_id,
            showtime,
            seats,
            payment_method
        )
        VALUES(?,?,?,?,?)
    """, (
        session["user"]["id"],
        movie_id,
        showtime,
        seats,
        payment_method
    ))

    conn.commit()
    conn.close()

    return {"status": "success"}

# =========================================================
# CONFIRMATION
# =========================================================

@app.route("/confirmation")
def confirmation():

    movie = request.args.get("movie")
    seats = request.args.get("seats")
    date = request.args.get("date")
    time = request.args.get("time")
    total = request.args.get("total")

    return render_template(
        "confirmation.html",
        movie=movie,
        seats=seats,
        date=date,
        time=time,
        total=total
    )


# =========================================================
# MY BOOKINGS
# =========================================================

@app.route("/my_booking")
def my_booking():

    conn = get_db()

    bookings = conn.execute("""
        SELECT bookings.*, movies.title
        FROM bookings
        JOIN movies
        ON bookings.movie_id = movies.id
        WHERE bookings.user_id=?
        ORDER BY bookings.id DESC
    """, (session["user"]["id"],)).fetchall()

    conn.close()

    return render_template(
        "my_booking.html",
        bookings=bookings
    )

# =========================================================
# MANAGE BOOKINGS
# =========================================================

@app.route("/manage_bookings")
def manage_bookings():

    conn = sqlite3.connect("cinema.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    bookings = cursor.execute("""

        SELECT
        bookings.id,
        movies.title,
        bookings.seats,
        bookings.showtime,
        bookings.payment_method,
        bookings.booking_time

        FROM bookings

        JOIN movies
        ON bookings.movie_id = movies.id

        ORDER BY bookings.id DESC

    """).fetchall()

    conn.close()

    return render_template(
        "manage_bookings.html",
        bookings=bookings
    )

# =========================================================
# GENERATE PDF TICKET
# =========================================================

@app.route("/generate_ticket")
def generate_ticket():

    movie = request.args.get("movie")
    seats = request.args.get("seats")
    date = request.args.get("date")
    time = request.args.get("time")
    total = request.args.get("total")

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=28
    )

    styles = getSampleStyleSheet()
    elements = []

    title = Paragraph(
        "<font size='24'><b>🎬 CinePlex Movie Ticket</b></font>",
        styles['Title']
    )

    elements.append(title)
    elements.append(Spacer(1, 25))

    details = f"""
    <font size='14'>
    <b>Movie:</b> {movie}<br/><br/>
    <b>Seats:</b> {seats}<br/><br/>
    <b>Date:</b> {date}<br/><br/>
    <b>Time:</b> {time}<br/><br/>
    <b>Total Paid:</b> ₹{total}<br/><br/>
    <b>Status:</b> Confirmed ✅<br/><br/>
    </font>
    """

    elements.append(
        Paragraph(details, styles['BodyText'])
    )

    elements.append(Spacer(1, 30))

    footer = Paragraph(
        "<font size='12' color='green'><b>Enjoy your movie experience 🍿</b></font>",
        styles['BodyText']
    )

    elements.append(footer)

    doc.build(elements)

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="movie_ticket.pdf",
        mimetype="application/pdf"
    )


# =========================================================
# VERIFY TICKET
# =========================================================

@app.route("/verify")
def verify():

    data = request.args.get("data")

    return render_template(
        "verify.html",
        data=data
    )

# =========================================================
# DELETE BOOKING
# =========================================================

@app.route("/delete_booking/<int:id>", methods=["POST"])
def delete_booking(id):

    conn = get_db()

    conn.execute("""
        DELETE FROM bookings
        WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect("/my_booking")


# =========================================================
# MANAGE USERS
# =========================================================

@app.route("/manage_users")
def manage_users():

    conn = sqlite3.connect("cinema.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    users = cursor.execute("""
        SELECT *
        FROM users
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return render_template(
        "manage_users.html",
        users=users
    )


@app.route("/fix-db")
def fix_db():

    conn = get_db()

    try:
        conn.execute("""
            ALTER TABLE bookings
            ADD COLUMN amount INTEGER DEFAULT 0
        """)

        # OPTIONAL:
        # update old bookings with values

        conn.execute("""
            UPDATE bookings
            SET amount = 200
            WHERE amount = 0
        """)

        conn.commit()

        message = "Database fixed successfully!"

    except Exception as e:
        message = str(e)

    conn.close()

    return message

@app.route("/revenue")
def revenue():

    if "admin" not in session:
        return redirect("/admin_login")

    conn = get_db()

    ticket_price = 200

    # =========================
    # TOTAL BOOKINGS
    # =========================
    total_bookings = conn.execute("""
        SELECT COUNT(*)
        FROM bookings
    """).fetchone()[0] or 0

    # =========================
    # TOTAL REVENUE
    # =========================
    total_revenue = total_bookings * ticket_price

    # =========================
    # TODAY BOOKINGS
    # =========================
    today_bookings = conn.execute("""
        SELECT COUNT(*)
        FROM bookings
        WHERE DATE(booking_time)=DATE('now')
    """).fetchone()[0] or 0

    # =========================
    # TODAY REVENUE
    # =========================
    today_revenue = today_bookings * ticket_price

    # =========================
    # REVENUE GRAPH
    # =========================
    revenue_rows = conn.execute("""
        SELECT DATE(booking_time), COUNT(*) * 200
        FROM bookings
        GROUP BY DATE(booking_time)
        ORDER BY DATE(booking_time)
    """).fetchall()

    revenue_labels = []
    revenue_data = []

    for row in revenue_rows:
        revenue_labels.append(row[0])
        revenue_data.append(row[1])

    # =========================
    # BOOKINGS GRAPH
    # =========================
    booking_rows = conn.execute("""
        SELECT DATE(booking_time), COUNT(*)
        FROM bookings
        GROUP BY DATE(booking_time)
        ORDER BY DATE(booking_time)
    """).fetchall()

    booking_labels = []
    booking_data = []

    for row in booking_rows:
        booking_labels.append(row[0])
        booking_data.append(row[1])

    # =========================
    # TOP MOVIES
    # =========================
    movie_rows = conn.execute("""
        SELECT movies.title, COUNT(bookings.id)
        FROM bookings
        JOIN movies
        ON bookings.movie_id = movies.id
        GROUP BY movies.title
        ORDER BY COUNT(bookings.id) DESC
        LIMIT 5
    """).fetchall()

    movie_labels = []
    movie_data = []

    for row in movie_rows:
        movie_labels.append(row[0])
        movie_data.append(row[1])

    conn.close()

    return render_template(
        "revenue.html",
        total_revenue=total_revenue,
        total_bookings=total_bookings,
        today_revenue=today_revenue,
        today_bookings=today_bookings,
        revenue_labels=revenue_labels,
        revenue_data=revenue_data,
        booking_labels=booking_labels,
        booking_data=booking_data,
        movie_labels=movie_labels,
        movie_data=movie_data
    )

# =========================================================
# MAIN
# =========================================================
if __name__ == "__main__":

    print("🚀 Server starting...")

    init_db()

    app.run(debug=True)