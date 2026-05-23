import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Mathe-Lernportal", layout="wide")

# Sidebar navigation
st.sidebar.title("🧮 Mathe-Trainer")
topic = st.sidebar.radio(
    "Wähle ein Thema:",
    [
        "Gleichungssysteme",
        "Einheitskreis",
        "Winkel von Vektoren",
        "Exponentialfunktionen",
        "Winkelfunktionen",
        "Stammfunktionen & Integral",
        "Abschluss-Quiz"
    ]
)

# Helper function for validation
def check_answer(user_val, correct_val, key):
    if user_val:
        try:
            val = float(user_val.replace(",", "."))
            if np.isclose(val, correct_val, atol=0.1):
                st.success("Richtig! Super gemacht! 🎉", key=f"succ_{key}")
            else:
                st.error(f"Nicht ganz. Richtig wäre {correct_val}.", key=f"err_{key}")
        except ValueError:
            st.warning("Bitte gib eine gültige Zahl ein.", key=f"warn_{key}")

# 1. Linear Equations
if topic == "Gleichungssysteme":
    st.title("Lineare Gleichungssysteme (LGS)")
    st.write("Ein LGS sucht den gemeinsamen Schnittpunkt zweier oder mehr Geraden.")
    
    col1, col2 = st.columns(2)
    with col1:
        c = st.slider("Verschiebe Achsenabschnitt (c) von Gerade 1", -3.0, 6.0, 1.0, 0.5)
        fig, ax = plt.subplots(figsize=(5, 4))
        x = np.linspace(-5, 5, 100)
        ax.plot(x, 2*x + c, label=f"y = 2x + {c:.1f}", color="#00a8ff")
        ax.plot(x, -x + 4, label="y = -x + 4", color="#e84118")
        ax.set_xlim(-5, 5)
        ax.set_ylim(-5, 10)
        ax.grid(True)
        ax.legend()
        st.pyplot(fig)
        
    with col2:
        st.subheader("Deine Aufgabe:")
        st.write("Löse das LGS:\n\n(1) $y = x + 2$\n\n(2) $y = -2x + 8$\n\nBerechne den x-Wert des Schnittpunkts!")
        ans = st.text_input("Deine Antwort für x:", key="lgs_ans")
        if st.button("Prüfen", key="btn_lgs"):
            check_answer(ans, 2.0, "lgs")

# 2. Unit Circle
elif topic == "Einheitskreis":
    st.title("Der Einheitskreis")
    st.write("Ein Kreis mit Radius $r = 1$. Der x-Wert entspricht dem Kosinus, der y-Wert dem Sinus.")
    
    col1, col2 = st.columns(2)
    with col1:
        deg = st.slider("Winkel Alpha (°)", 0, 360, 45)
        rad = np.radians(deg)
        x_val, y_val = np.cos(rad), np.sin(rad)
        
        fig, ax = plt.subplots(figsize=(4, 4))
        t = np.linspace(0, 2*np.pi, 100)
        ax.plot(np.cos(t), np.sin(t), color="gray", linestyle="--")
        ax.plot([0, x_val], [0, y_val], color="black", marker="o", linewidth=2)
        ax.plot([x_val, x_val], [0, y_val], color="#e84118", label=f"Sinus: {y_val:.2f}", linewidth=2)
        ax.plot([0, x_val], [0, 0], color="#00a8ff", label=f"Kosinus: {x_val:.2f}", linewidth=2)
        ax.set_xlim(-1.2, 1.2)
        ax.set_ylim(-1.2, 1.2)
        ax.axhline(0, color='black', linewidth=0.5)
        ax.axvline(0, color='black', linewidth=0.5)
        ax.grid(True)
        ax.legend()
        st.pyplot(fig)
        
    with col2:
        st.subheader("Aufgabe:")
        st.write("Welchen Wert hat der Sinus bei genau 90°?")
        ans = st.text_input("Deine Antwort:", key="circle_ans")
        if st.button("Prüfen", key="btn_circle"):
            check_answer(ans, 1.0, "circle")

# 3. Vector Angle
elif topic == "Winkel von Vektoren":
    st.title("Winkelmaß von Vektoren")
    st.write("Formel über das Skalarprodukt: $\cos(\\alpha) = \\frac{\\vec{a} \\cdot \\vec{b}}{|\\vec{a}| \\cdot |\\vec{b}|}$")
    
    col1, col2 = st.columns(2)
    with col1:
        y2 = st.slider("Vektor b Y-Koordinate anpassen", 0.0, 4.0, 2.0, 0.5)
        a = np.array([4, 0])
        b = np.array([3, y2])
        
        fig, ax = plt.subplots(figsize=(4, 4))
        ax.quiver(0, 0, a[0], a[1], angles='xy', scale_units='xy', scale=1, color='#00a8ff', label="Vektor a")
        ax.quiver(0, 0, b[0], b[1], angles='xy', scale_units='xy', scale=1, color='#e84118', label="Vektor b")
        
        cos_alpha = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
        alpha = np.degrees(np.arccos(np.clip(cos_alpha, -1.0, 1.0)))
        
        ax.set_title(f"Winkel Alpha: {alpha:.1f}°")
        ax.set_xlim(-1, 5)
        ax.set_ylim(-1, 5)
        ax.grid(True)
        ax.legend()
        st.pyplot(fig)
        
    with col2:
        st.subheader("Aufgabe:")
        st.write("Wenn Vektor $\\vec{a}=[4, 0]$ und Vektor $\\vec{b}=[0, 3]$ ist, welchen Winkel (in Grad) besitzen sie zueinander?")
        ans = st.text_input("Deine Antwort (°):", key="vec_ans")
        if st.button("Prüfen", key="btn_vec"):
            check_answer(ans, 90.0, "vec")

# 4. Exponential Functions
elif topic == "Exponentialfunktionen":
    st.title("Exponentialfunktionen")
    st.write("Formel: $f(x) = a \\cdot b^x$.")
    
    col1, col2 = st.columns(2)
    with col1:
        b = st.slider("Wachstumsfaktor (b)", 0.1, 3.0, 2.0, 0.1)
        fig, ax = plt.subplots(figsize=(5, 3))
        x = np.linspace(-2, 4, 100)
        ax.plot(x, 1 * (b**x), color="#4cd137", linewidth=2, label=f"f(x) = 1 · ({b:.2f})^x")
        ax.set_ylim(0, 10)
        ax.grid(True)
        ax.legend()
        st.pyplot(fig)
        
    with col2:
        st.subheader("Aufgabe:")
        st.write("Gegeben: $f(x) = 3 \\cdot 2^x$.\n\nBerechne den Funktionswert für $x = 2$!")
        ans = st.text_input("Deine Antwort:", key="exp_ans")
        if st.button("Prüfen", key="btn_exp"):
            check_answer(ans, 12.0, "exp")

# 5. Trigonometric Functions
elif topic == "Winkelfunktionen":
    st.title("Winkelfunktionen (Sinus & Kosinus)")
    st.write("Periodische Schwingungen verändern sich durch die Amplitude: $f(x) = a \\cdot \sin(x)$.")
    
    col1, col2 = st.columns(2)
    with col1:
        amp = st.slider("Streckung/Amplitude (a)", 0.5, 3.0, 1.0, 0.1)
        fig, ax = plt.subplots(figsize=(5, 3))
        x = np.linspace(0, 2*np.pi, 200)
        ax.plot(x, amp * np.sin(x), color="#00a8ff", linewidth=2, label=f"f(x) = {amp:.1f} · sin(x)")
        ax.set_ylim(-3.5, 3.5)
        ax.axhline(0, color='black', linewidth=0.5)
        ax.grid(True)
        ax.legend()
        st.pyplot(fig)
        
    with col2:
        st.subheader("Aufgabe:")
        st.write("Wie lautet die maximale Höhe (Amplitude) der Funktion $f(x) = 2.5 \\cdot \sin(x)$?")
        ans = st.text_input("Deine Antwort:", key="trig_ans")
        if st.button("Prüfen", key="btn_trig"):
            check_answer(ans, 2.5, "trig")

# 6. Integrals
elif topic == "Stammfunktionen & Integral":
    st.title("Stammfunktionen & Integral")
    st.write("Das bestimmte Integral berechnet die Fläche zwischen Kurve und der x-Achse.")
    
    col1, col2 = st.columns(2)
    with col1:
        x_max = st.slider("Obere Grenze (b)", 0.5, 3.0, 2.0, 0.1)
        fig, ax = plt.subplots(figsize=(5, 3))
        x = np.linspace(0, 3, 100)
        ax.plot(x, x**2, color="#2f3640", linewidth=2, label="f(x) = x²")
        
        x_fill = np.linspace(0, x_max, 50)
        ax.fill_between(x_fill, x_fill**2, color="#9c88ff", alpha=0.5, label=f"Fläche von 0 bis {x_max:.1f}")
        area = (1/3) * (x_max**3)
        ax.set_title(f"Flächeninhalt: {area:.2f}")
        ax.set_ylim(0, 9)
        ax.grid(True)
        ax.legend()
        st.pyplot(fig)
        
    with col2:
        st.subheader("Aufgabe:")
        st.write("Bilde die Stammfunktion von $f(x) = 3x^2$.\n\nWie lautet der Koeffizient vor dem $x^3$? (Also $F(x) = ? \\cdot x^3$)")
        ans = st.text_input("Deine Antwort:", key="int_ans")
        if st.button("Prüfen", key="btn_int"):
            check_answer(ans, 1.0, "int")

# 7. Quiz
elif topic == "Abschluss-Quiz":
    st.title("Abschluss-Quiz")
    st.write("Beantworte alle Fragen, um dein Wissen zu testen!")
    
    q1 = st.text_input("1. Wo schneiden sich y = x + 1 und y = -x + 3? (x-Wert)", key="q1")
    q2 = st.text_input("2. Welchen Wert hat der cos(0°) am Einheitskreis?", key="q2")
    q3 = st.text_input("3. Vektor a=[2,0], b=[0,5]. Welchen Winkel (° ) schließen sie ein?", key="q3")
    q4 = st.text_input("4. Was ist das Integral von f(x)=2x in den Grenzen von 0 bis 3? (Tipp: F(x)=x²)", key="q4")
    
    if st.button("Quiz auswerten"):
        score = 0
        if q1.strip() == "1": score += 1
        if q2.strip() == "1": score += 1
        if q3.strip() == "90": score += 1
        if q4.strip() == "9": score += 1
        st.info(f"Du hast {score} von 4 Punkten erreicht!")