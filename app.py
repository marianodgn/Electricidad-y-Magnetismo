import streamlit as st
import streamlit.components.v1 as components

# ==========================================
# 1. Configuración de la página
# ==========================================
st.set_page_config(
    page_title="Laboratorio de Física",
    page_icon="⚛️",
    layout="wide"
)

# ==========================================
# 2. SISTEMA DE AUTENTICACIÓN (La Puerta)
# ==========================================
def check_password():
    if "autenticado" not in st.session_state:
        st.session_state["autenticado"] = False

    if not st.session_state["autenticado"]:
        st.markdown(
            "<h2 style='text-align: center; color: #66fcf1; margin-top: 50px;'>"
            "🔒 Acceso Restringido - Laboratorio Virtual</h2>",
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            st.markdown(
                "<div style='background: rgba(31, 40, 51, 0.8); padding: 20px; "
                "border-radius: 10px; border: 1px solid #45a29e;'>",
                unsafe_allow_html=True
            )

            usuario = st.text_input("Usuario:")
            clave = st.text_input("Contraseña:", type="password")

            if st.button("INGRESAR AL LABORATORIO"):
                if usuario == "EYMUNGS" and clave == "2026GUILLERMO":
                    st.session_state["autenticado"] = True
                    st.rerun()
                else:
                    st.error(
                        "🚫 Credenciales incorrectas. Verifique mayúsculas "
                        "y vuelva a intentar."
                    )

            st.markdown("</div>", unsafe_allow_html=True)

        return False

    return True


if not check_password():
    st.stop()

# ==========================================
# 3. Menú de Navegación Lateral
# ==========================================
st.sidebar.title("🎛️ Panel de Control")

if st.sidebar.button("🚪 Cerrar Sesión"):
    st.session_state["autenticado"] = False
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("Seleccione el entorno virtual a ejecutar:")

modulo_elegido = st.sidebar.radio(
    "Módulos disponibles:",
    [
        "🧲 Inducción Electromagnética",
        "🔌 Circuitos Eléctricos (Kirchhoff)"
    ]
)

# ==========================================
# 4. Renderizado principal
# ==========================================
st.title(f"Laboratorio Virtual: {modulo_elegido}")
st.markdown("---")

# ==========================================================
# MÓDULO 1: INDUCCIÓN ELECTROMAGNÉTICA
# ==========================================================
if modulo_elegido == "🧲 Inducción Electromagnética":

    st.markdown(
        """
        Análisis interactivo de ingreso y salida de espiras cuadradas en un campo magnético.
        Utilice las pestañas inferiores para explorar la simulación, repasar la teoría o seguir la resolución guiada paso a paso.
        """
    )

    html_induccion = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        :root {
            --bg-color: #f0f2f5;
            --panel-bg: #ffffff;
            --text-color: #333333;
            --primary: #1a5276;
            --secondary: #2980b9;
            --accent: #e67e22;
            --danger: #c0392b;
            --success: #27ae60;
            --border-radius: 10px;
        }

        body {
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            margin: 0;
            padding: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        /* Pestañas */
        .tab-container { width: 100%; max-width: 1250px; margin-bottom: 20px; }
        .tabs { display: flex; gap: 5px; border-bottom: 2px solid var(--secondary); flex-wrap: wrap; }
        .tab-btn {
            background-color: #e1e8ed; color: var(--text-color);
            border: none; padding: 12px 24px; font-size: 16px; font-weight: bold;
            cursor: pointer; border-radius: 8px 8px 0 0;
            transition: all 0.3s;
        }
        .tab-btn:hover { background-color: #d1d8dd; }
        .tab-btn.active { background-color: var(--secondary); color: white; }
        
        .tab-content { display: none; padding: 20px 0; }
        .tab-content.active { display: flex; }

        /* Contenedor principal de la Simulación */
        .sim-layout {
            display: flex; flex-direction: row; gap: 20px; width: 100%;
            justify-content: center; flex-wrap: wrap;
        }

        .left-col { display: flex; flex-direction: column; gap: 15px; flex: 1; max-width: 800px; }
        .right-col { display: flex; flex-direction: column; gap: 15px; width: 440px; }

        canvas {
            background-color: #fff; border-radius: var(--border-radius);
            box-shadow: 0 4px 10px rgba(0,0,0,0.1); border: 1px solid #ddd; width: 100%;
        }

        .panel {
            background: var(--panel-bg); padding: 20px; border-radius: var(--border-radius);
            box-shadow: 0 4px 10px rgba(0,0,0,0.1); display: flex; flex-direction: column; gap: 12px;
        }

        .panel h2 { margin-top: 0; color: var(--primary); border-bottom: 2px solid var(--secondary); padding-bottom: 5px; font-size: 1.2em; }

        .control-group { display: flex; flex-direction: column; gap: 5px; margin-bottom: 8px; }
        .control-group label { font-weight: bold; font-size: 0.9em; display: flex; justify-content: space-between;}
        .control-group select, .control-group input { padding: 5px; border-radius: 5px; border: 1px solid #ccc; }
        .control-row { display: flex; gap: 15px; }
        .control-row > div { flex: 1; }

        .btn-row { display: flex; gap: 10px; margin-top: 10px; }
        button.action-btn {
            background-color: var(--secondary); color: white; border: none;
            padding: 10px 16px; border-radius: 5px; cursor: pointer; font-weight: bold; flex: 1;
            font-size: 0.95em; transition: background-color 0.2s;
        }
        button.action-btn:hover:not(:disabled) { background-color: var(--primary); }
        button.action-btn:disabled { background-color: #bdc3c7; cursor: not-allowed; }
        button#btnReset { background-color: #95a5a6; }
        button#btnReset:hover { background-color: #7f8c8d; }

        .status-badge {
            display: inline-block; padding: 5px 10px; border-radius: 4px;
            color: white; font-weight: bold; text-transform: uppercase; font-size: 0.85em;
            background-color: var(--primary); text-align: center;
        }

        /* Bloque matemático */
        .math-block {
            background: #1a252c; 
            color: #ecf0f1;
            padding: 15px; 
            border-left: 5px solid var(--accent);
            border-radius: 6px; 
            font-family: "Courier New", Courier, monospace; 
            font-size: 0.95em; 
            line-height: 1.7;
        }

        .math-block b { color: #66fcf1; }
        .highlight { font-weight: bold; color: #ff4757; }
        .force-highlight { font-weight: bold; color: #2ed573; }

        /* Estilos Teoría y Resolución Paso a Paso */
        .theory-content { background: white; padding: 30px; border-radius: var(--border-radius); box-shadow: 0 4px 10px rgba(0,0,0,0.1); width: 100%; line-height: 1.6; font-size: 1.05em; }
        .theory-content h3 { color: var(--secondary); border-bottom: 1px solid #eee; padding-bottom: 5px; }
        .theory-content ul { padding-left: 20px; }

        /* Stepper UI */
        .step-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px solid #eee;
            padding-bottom: 12px;
            margin-bottom: 15px;
            flex-wrap: wrap;
            gap: 10px;
        }
        .step-dots {
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
        }
        .step-dot {
            width: 32px;
            height: 32px;
            border-radius: 50%;
            background: #e1e8ed;
            color: #333;
            font-weight: bold;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            border: 2px solid transparent;
            transition: all 0.2s;
            font-size: 0.9em;
        }
        .step-dot:hover { background: #d0d7de; }
        .step-dot.active {
            background: var(--secondary);
            color: white;
            border-color: var(--primary);
            transform: scale(1.1);
        }
        .step-dot.completed {
            background: #d4efdf;
            color: var(--success);
            border-color: var(--success);
        }

        .formula-box {
            background: #1a252c;
            color: #ffffff;
            padding: 18px;
            border-radius: 8px;
            font-family: "Courier New", Courier, monospace;
            font-size: 1.05em;
            line-height: 1.7;
            margin: 15px 0;
            border-left: 5px solid #66fcf1;
        }
        .formula-box span.var { color: #66fcf1; font-weight: bold; }
        .formula-box span.res { color: #2ed573; font-weight: bold; font-size: 1.1em; }
        .formula-box span.warn { color: #f1c40f; font-weight: bold; }

        .pedagogical-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 15px;
            margin-top: 15px;
        }
        .tip-box {
            background: #fef9e7;
            border-left: 5px solid #f1c40f;
            padding: 15px;
            border-radius: 6px;
            font-size: 0.95em;
        }
        .tip-box h4 { margin: 0 0 8px 0; color: #b7950b; display: flex; align-items: center; gap: 6px; }

        .reminder-box {
            background: #ebf5fb;
            border-left: 5px solid #2980b9;
            padding: 15px;
            border-radius: 6px;
            font-size: 0.95em;
        }
        .reminder-box h4 { margin: 0 0 8px 0; color: #1a5276; display: flex; align-items: center; gap: 6px; }

        .caution-box {
            background: #fdedec;
            border-left: 5px solid #e74c3c;
            padding: 15px;
            border-radius: 6px;
            font-size: 0.95em;
            margin-top: 15px;
        }
        .caution-box h4 { margin: 0 0 8px 0; color: #922b21; display: flex; align-items: center; gap: 6px; }
    </style>
</head>
<body>

    <div class="tab-container">
        <div class="tabs">
            <button class="tab-btn active" onclick="openTab(event, 'simulacion')">Simulación Interactiva</button>
            <button class="tab-btn" onclick="openTab(event, 'pasos')">Resolución Paso a Paso</button>
            <button class="tab-btn" onclick="openTab(event, 'teoria')">Resumen Teórico</button>
        </div>

        <!-- PESTAÑA 1: SIMULACIÓN -->
        <div id="simulacion" class="tab-content active sim-layout">
            <div class="left-col">
                <canvas id="simCanvas" width="800" height="350"></canvas>
                
                <div class="panel">
                    <h2>Controles del Sistema</h2>
                    <div class="control-row">
                        <div class="control-group">
                            <label>Lado de la espira (L): <span id="sizeVal">0.10 m</span></label>
                            <input type="range" id="sizeSlider" min="0.05" max="0.15" step="0.01" value="0.10">
                        </div>
                        <div class="control-group">
                            <label>Nº Vueltas (N): <span id="nVal">10</span></label>
                            <input type="range" id="nSlider" min="1" max="50" step="1" value="10">
                        </div>
                        <div class="control-group">
                            <label>Velocidad (v): <span id="vVal">5 m/s</span></label>
                            <input type="range" id="vSlider" min="1" max="20" step="1" value="5">
                        </div>
                    </div>
                    <div class="control-row">
                        <div class="control-group">
                            <label>Intensidad del Campo (B): <span id="bVal">0.1 T</span></label>
                            <input type="range" id="bSlider" min="0" max="2" step="0.05" value="0.1">
                        </div>
                        <div class="control-group">
                            <label>Dirección del Campo (B):</label>
                            <select id="dirSelect">
                                <option value="z_out">+Z (Saliente ⊙)</option>
                                <option value="z_in">-Z (Entrante ⊗)</option>
                                <option value="x">+X (Derecha →)</option>
                                <option value="y">+Y (Arriba ↑)</option>
                            </select>
                        </div>
                    </div>
                    <div class="btn-row">
                        <button id="btnPlay" class="action-btn">Pausar</button>
                        <button id="btnReset" class="action-btn">Reiniciar Cruce</button>
                    </div>
                </div>
            </div>

            <div class="right-col">
                <div class="panel" style="flex-grow: 1;">
                    <h2>Análisis Matemático Físico</h2>
                    <div style="display:flex; justify-content: space-between; align-items: center;">
                        <span>Estado:</span>
                        <span id="faseActual" class="status-badge">AFUERA</span>
                    </div>
                    <div class="math-block" id="mathDetails">
                        <!-- Generado por JS -->
                    </div>
                    <div id="explanationText" style="font-size: 0.9em; color: #333; margin-top: 5px; background: #fdf2e9; padding: 10px; border-radius: 5px; border-left: 4px solid var(--accent); font-weight: bold;">
                        <!-- Explicación conceptual -->
                    </div>
                </div>
            </div>
        </div>

        <!-- PESTAÑA 2: RESOLUCIÓN PASO A PASO -->
        <div id="pasos" class="tab-content">
            <div class="theory-content">
                <div class="step-header">
                    <div>
                        <span id="stepBadge" class="status-badge" style="background-color: var(--secondary);">Paso 1 de 8</span>
                        <h2 id="stepTitle" style="margin: 8px 0 0 0; color: var(--primary);">Título del paso</h2>
                    </div>
                    <div class="step-dots" id="stepDotsContainer">
                        <!-- Botones circulares 1..8 generados por JS -->
                    </div>
                </div>

                <div id="stepBody">
                    <!-- Contenido dinámico del paso -->
                </div>

                <div class="btn-row" style="margin-top: 25px; border-top: 1px solid #eee; padding-top: 15px;">
                    <button id="btnPrevStep" class="action-btn" style="background-color: #7f8c8d;" onclick="changeStep(-1)">⬅ Paso Anterior</button>
                    <button id="btnNextStep" class="action-btn" onclick="changeStep(1)">Paso Siguiente ➡</button>
                </div>
            </div>
        </div>

        <!-- PESTAÑA 3: TEORÍA -->
        <div id="teoria" class="tab-content">
            <div class="theory-content">
                <h2>Resumen Teórico: Inducción y Fuerzas Magnéticas</h2>
                
                <h3>1. Flujo Magnético (Φ)</h3>
                <p>El flujo magnético mide la cantidad de líneas de campo que atraviesan el área de la espira. Se calcula como el producto escalar entre el vector Campo Magnético (B) y el vector Área (A, que es perpendicular a la superficie de la espira).</p>
                <p><b>Φ = B · A · cos(θ)</b></p>
                <p><i>Nota clave:</i> Si el campo magnético apunta en el eje X (derecha) o Y (arriba), es paralelo a la superficie del monitor (θ = 90° con la normal). El flujo es 0 y no habrá inducción. El campo <b>debe</b> tener componente Z (entrante o saliente) para generar flujo.</p>

                <h3>2. Ley de Faraday</h3>
                <p>Establece que la fuerza electromotriz (fem, ε) inducida en un circuito es directamente proporcional a la rapidez con que cambia el flujo magnético en el tiempo.</p>
                <p><b>ε<sub>ind</sub> = - N · (dΦ / dt)</b> (donde N es el número de espiras)</p>
                <ul>
                    <li>Si la espira <b>ingresa</b> al campo, el área dentro del campo aumenta, el flujo aumenta.</li>
                    <li>Si la espira <b>sale</b> del campo, el área dentro del campo disminuye, el flujo disminuye.</li>
                    <li>Si está totalmente adentro o afuera, el flujo es constante y <b>ε<sub>ind</sub> = 0</b>.</li>
                </ul>

                <h3>3. Ley de Lenz</h3>
                <p>El signo negativo en la Ley de Faraday es la Ley de Lenz. Nos dice que la corriente inducida tendrá un sentido tal que generará un campo magnético propio que se <b>opondrá</b> al cambio de flujo original.</p>
                <ul>
                    <li><i>Ejemplo:</i> Si entras a un campo Saliente, el flujo saliente aumenta. La espira crea un campo Entrante para compensar, induciendo corriente Horaria.</li>
                </ul>

                <h3>4. Fuerza de Lorentz (Fuerza Magnética)</h3>
                <p>Un cable con corriente (I) dentro de un campo magnético (B) experimenta una fuerza. Al cruzar la frontera del campo, solo un segmento transversal sufre esta fuerza (los segmentos superior e inferior sufren fuerzas que se cancelan verticalmente).</p>
                <p><b>F<sub>m</sub> = N · I · L<sub>efectivo</sub> · B</b> (dirección por regla de la mano derecha)</p>
                <p>Esta fuerza magnética <b>siempre se opone al movimiento</b> actuando como un freno magnético. Por ello, para mantener velocidad constante, una <b>Fuerza Externa (F<sub>ext</sub>)</b> debe ser aplicada de igual magnitud pero en sentido opuesto (F<sub>ext</sub> = -F<sub>m</sub>).</p>
            </div>
        </div>
    </div>

    <script>
        // --- GESTIÓN DE PESTAÑAS ---
        function openTab(evt, tabName) {
            let i, tabcontent, tablinks;
            tabcontent = document.getElementsByClassName("tab-content");
            for (i = 0; i < tabcontent.length; i++) tabcontent[i].style.display = "none";
            tablinks = document.getElementsByClassName("tab-btn");
            for (i = 0; i < tablinks.length; i++) tablinks[i].className = tablinks[i].className.replace(" active", "");
            document.getElementById(tabName).style.display = "flex";
            evt.currentTarget.className += " active";
        }

        // --- LÓGICA DE RESOLUCIÓN PASO A PASO ---
        const stepsData = [
            {
                title: "Lectura del Enunciado, Datos y Sistema de Referencia",
                content: `
                    <p>Antes de plantear ecuaciones, extraemos todos los datos del problema en el <b>Sistema Internacional (SI)</b> y definimos nuestros ejes coordenados:</p>
                    <div class="formula-box">
                        • <span class="var">Lado de la bobina (L):</span> 10 cm = <b>0,10 m</b><br>
                        • <span class="var">Número de vueltas (N):</span> <b>10 espiras</b><br>
                        • <span class="var">Resistencia eléctrica (R):</span> <b>10 Ω</b><br>
                        • <span class="var">FEM de la pila (ε_pila):</span> <b>1 V</b> (polo positivo arriba, impulsa corriente en sentido <b>HORARIO</b>)<br>
                        • <span class="var">Campo magnético (B):</span> <b>0,1 T</b> saliente (<b>+k̂</b> o eje +Z)<br>
                        • <span class="var">Velocidad de traslación (v):</span> constante hacia la derecha (<b>+î</b> o eje +X)
                    </div>
                    <div class="pedagogical-grid">
                        <div class="tip-box">
                            <h4>💡 Tip Pedagógico</h4>
                            Siempre convierte los centímetros a metros (10 cm = 0,1 m) antes de empezar. Así te aseguras de que las fuerzas resulten directamente en Newtons (N) y el flujo en Webers (Wb).
                        </div>
                        <div class="reminder-box">
                            <h4>📘 Recordatorio Teórico</h4>
                            El enunciado indica <i>"despreciamos la inductancia de la espira"</i>. Esto significa que no hay autoinducción y los cambios de corriente frente a variaciones de flujo son instantáneos (Ley de Ohm directa).
                        </div>
                    </div>
                `
            },
            {
                title: "Inciso a) - Fase 1: Bobina completamente DENTRO del campo",
                content: `
                    <p>Analizamos qué ocurre mientras los cuatro lados de la bobina cuadrada se trasladan íntegramente dentro de la región donde existe el campo magnético uniforme <b>B</b>.</p>
                    <div class="formula-box">
                        1. <span class="var">Flujo Magnético total:</span><br>
                        &nbsp;&nbsp;&nbsp;Φ_B = N · B · A = 10 · (0,1 T) · (0,1 m)² = <span class="res">0,01 Wb (Constante)</span><br><br>
                        2. <span class="var">FEM Inducida (Ley de Faraday):</span><br>
                        &nbsp;&nbsp;&nbsp;ε_ind = - dΦ_B / dt = <span class="res">0 V</span> (porque Φ_B no cambia con el tiempo)<br><br>
                        3. <span class="var">Corriente en la bobina:</span><br>
                        &nbsp;&nbsp;&nbsp;I_inducida = <span class="res">0 A</span><br>
                        &nbsp;&nbsp;&nbsp;I_total = I_pila = ε_pila / R = 1 V / 10 Ω = <span class="res">0,1 A (Sentido HORARIO)</span>
                    </div>
                    <div class="pedagogical-grid">
                        <div class="tip-box">
                            <h4>💡 Tip Pedagógico</h4>
                            No confundas <b>tener flujo magnético</b> con <b>tener variación de flujo</b>. Aunque pasan líneas de campo por la bobina (Φ_B = 0,01 Wb), la cantidad de líneas no aumenta ni disminuye al moverse dentro de una zona uniforme.
                        </div>
                        <div class="reminder-box">
                            <h4>📘 Recordatorio Teórico</h4>
                            La pila conectada en la rama izquierda tiene su borne largo (+) arriba y el corto (-) abajo, por lo que establece de base una corriente convencional de 0,1 A en sentido horario.
                        </div>
                    </div>
                `
            },
            {
                title: "Inciso b) - Fase 1: Fuerza externa DENTRO del campo",
                content: `
                    <p>Con la corriente de <b>0,1 A</b> circulando en sentido horario, calculamos la fuerza magnética sobre cada uno de los 4 lados de la bobina (1-2 superior, 2-3 derecho, 3-4 inferior, 4-1 izquierdo):</p>
                    <div class="formula-box">
                        • <span class="var">Magnitud en cada lado:</span> F = N · I · L · B = 10 · (0,1 A) · (0,1 m) · (0,1 T) = <b>0,01 N</b><br>
                        • <span class="var">Lado superior (1→2, corriente +î):</span> F_12 = 0,01 N (<b>-ĵ</b>, hacia abajo)<br>
                        • <span class="var">Lado inferior (3→4, corriente -î):</span> F_34 = 0,01 N (<b>+ĵ</b>, hacia arriba)<br>
                        • <span class="var">Lado derecho (2→3, corriente -ĵ):</span> F_23 = 0,01 N (<b>-î</b>, hacia izquierda)<br>
                        • <span class="var">Lado izquierdo (4→1, corriente +ĵ):</span> F_41 = 0,01 N (<b>+î</b>, hacia derecha)<br><br>
                        <span class="var">Fuerza Magnética Neta:</span> ΣF_mag = F_12 + F_34 + F_23 + F_41 = <span class="res">0 N</span><br>
                        <span class="var">Fuerza Externa necesaria:</span> Para mantener v = cte (a = 0) ⇒ <span class="res">F_ext = 0 N</span>
                    </div>
                    <div class="pedagogical-grid">
                        <div class="reminder-box">
                            <h4>📘 Recordatorio Teórico</h4>
                            Una espira cerrada con corriente constante sumergida completamente en un campo magnético <b>uniforme</b> siempre experimenta una fuerza magnética neta nula, porque las fuerzas sobre lados opuestos se cancelan de a pares.
                        </div>
                        <div class="tip-box">
                            <h4>💡 Tip Pedagógico</h4>
                            Por Primera Ley de Newton, si la velocidad es constante, la aceleración es cero. Como no hay fuerza magnética neta frenando ni acelerando la bobina, no hace falta aplicar fuerza externa.
                        </div>
                    </div>
                `
            },
            {
                title: "Inciso a) - Fase 2: Magnitud de la FEM y Corriente al SALIR",
                content: `
                    <p>En el instante en que el lado derecho (2-3) abandona la región con campo, el área sumergida disminuye a medida que la bobina avanza una distancia <i>x(t)</i>:</p>
                    <div class="formula-box">
                        1. <span class="var">Flujo en función del tiempo:</span><br>
                        &nbsp;&nbsp;&nbsp;Φ_B(t) = N · B · L · x(t)  <i>(donde x(t) es el ancho que aún queda dentro)</i><br><br>
                        2. <span class="var">Derivamos respecto al tiempo (dx/dt = -v):</span><br>
                        &nbsp;&nbsp;&nbsp;|ε_ind| = |dΦ_B / dt| = N · B · L · v<br>
                        &nbsp;&nbsp;&nbsp;|ε_ind| = 10 · (0,1 T) · (0,1 m) · v = <span class="res">0,1 · v  [Volts]</span><br><br>
                        3. <span class="var">Corriente Inducida (magnitud):</span><br>
                        &nbsp;&nbsp;&nbsp;|I_ind| = |ε_ind| / R = (0,1 · v) / 10 Ω = <span class="res">0,01 · v  [Amperes]</span>
                    </div>
                    <div class="caution-box">
                        <h4>⚠️ ¡Cuidado con este error aritmético común!</h4>
                        Al multiplicar <b>10 × 0,1 × 0,1</b>, el resultado es <b>0,1</b> (no 1). Por lo tanto, la FEM inducida es <b>0,1·v</b> y al dividir por R = 10 Ω obtenemos <b>I_ind = 0,01·v</b>.
                    </div>
                `
            },
            {
                title: "Inciso a) - Fase 2: Sentido de circulación y Corriente Neta al SALIR",
                content: `
                    <p>Determinamos el sentido de la corriente inducida aplicando la <b>Ley de Lenz</b> y luego combinamos su efecto con la pila de 1 V:</p>
                    <div class="formula-box">
                        • <span class="var">Análisis de Lenz:</span> Al salir de la región, el flujo magnético saliente (⊙) <b>disminuye</b>. Para oponerse a esta pérdida, la bobina genera un campo magnético propio también saliente (⊙).<br>
                        • <span class="var">Regla de la mano derecha:</span> Un campo saliente requiere una corriente inducida en sentido <span class="res">ANTIHORARIO</span>.<br><br>
                        • <span class="var">Corriente Neta (superposición):</span> Como la pila impulsa corriente <b>horaria (0,1 A)</b> y la inducción es <b>antihoraria (0,01·v)</b>, ambas compiten restándose:<br>
                        &nbsp;&nbsp;&nbsp;<span class="res">I_total = 0,1 - 0,01·v  [A]</span> <i>(tomando sentido horario como positivo)</i>
                    </div>
                    <div class="pedagogical-grid">
                        <div class="tip-box">
                            <h4>💡 Tip Pedagógico (¡Pruébalo en la Simulación!)</h4>
                            • Si <b>v &lt; 10 m/s</b> (ej. v = 5 m/s): gana la pila y la corriente neta sigue siendo <b>horaria</b>.<br>
                            • Si <b>v = 10 m/s</b>: la FEM inducida vale 1 V y anula exactamente a la pila (<b>I_total = 0</b>).<br>
                            • Si <b>v &gt; 10 m/s</b>: domina la inducción y la corriente neta se invierte a <b>antihoraria</b>.
                        </div>
                        <div class="reminder-box">
                            <h4>📘 Recordatorio Teórico</h4>
                            La Ley de Lenz expresa la conservación de la energía: la naturaleza siempre se opone al cambio de flujo magnético que origina la inducción.
                        </div>
                    </div>
                `
            },
            {
                title: "Inciso b) - Fase 2: Fuerza Externa necesaria al SALIR",
                content: `
                    <p>Mientras la bobina está saliendo, el lado derecho (2-3) ya está fuera del campo (F_23 = 0). Los lados superior e inferior siguen cancelándose verticalmente. Solo actúa fuerza magnética sobre el <b>lado izquierdo (4-1)</b>:</p>
                    <div class="formula-box">
                        1. <span class="var">Fuerza magnética sobre el lado izquierdo (4-1):</span><br>
                        &nbsp;&nbsp;&nbsp;F_41 = N · I_total · (L ĵ × B k̂) = N · I_total · L · B (+î)<br>
                        &nbsp;&nbsp;&nbsp;F_41 = 10 · (0,1 - 0,01·v) · (0,1 m) · (0,1 T) (+î)<br>
                        &nbsp;&nbsp;&nbsp;F_41 = <span class="warn">0,1 · (0,1 - 0,01·v) (+î)  [N]</span><br><br>
                        2. <span class="var">Equilibrio dinámico (v = constante ⇒ ΣF = 0):</span><br>
                        &nbsp;&nbsp;&nbsp;F_41 + F_ext = 0  ⇒  F_ext = - F_41<br>
                        &nbsp;&nbsp;&nbsp;<span class="res">F_ext = - 0,1 · (0,1 - 0,01·v) î = (0,001·v - 0,01) î  [N]</span>
                    </div>
                    <div class="pedagogical-grid">
                        <div class="tip-box">
                            <h4>💡 Interpretación física del signo</h4>
                            • Si <b>v &lt; 10 m/s</b>: la corriente neta es horaria, por lo que el campo magnético <i>empuja</i> la espira hacia la derecha (+î). Para que no acelere, debes frenarla aplicando F_ext hacia la <b>IZQUIERDA (-î)</b>.<br>
                            • Si <b>v &gt; 10 m/s</b>: la corriente neta es antihoraria, el campo magnético <i>frena</i> la espira (-î) y debes tirar de ella hacia la <b>DERECHA (+î)</b>.
                        </div>
                        <div class="reminder-box">
                            <h4>📘 Recordatorio Teórico</h4>
                            Recuerda el producto vectorial de versores: <b>ĵ × k̂ = +î</b>. Si la corriente sube por el lado izquierdo (+ĵ) y el campo sale (+k̂), la fuerza apunta a la derecha (+î).
                        </div>
                    </div>
                `
            },
            {
                title: "Incisos a) y b) - Fase 3: Cuando ya SALIÓ completamente",
                content: `
                    <p>Una vez que el lado izquierdo (4-1) cruza la frontera y toda la bobina queda en la región sin campo magnético (B = 0):</p>
                    <div class="formula-box">
                        • <span class="var">Flujo Magnético:</span> Φ_B = 0 Wb (Constante)<br>
                        • <span class="var">FEM y Corriente Inducida:</span> ε_ind = 0 V  ⇒  <span class="res">I_inducida = 0 A</span><br>
                        • <span class="var">Corriente en la bobina:</span> <span class="res">I_total = 0,1 A (Sentido HORARIO, solo por la pila)</span><br>
                        • <span class="var">Fuerza Magnética y Externa:</span> Como B = 0 ⇒ F_mag = 0 ⇒ <span class="res">F_ext = 0 N</span>
                    </div>
                    <div class="reminder-box">
                        <h4>📘 Recordatorio Teórico</h4>
                        Fuera de la región magnetizada no existe interacción magnética con las cargas en movimiento del conductor. La bobina continúa moviéndose con velocidad constante por inercia (Primera Ley de Newton) sin requerir fuerza externa.
                    </div>
                `
            },
            {
                title: "Cuadro Resumen Final de Resultados",
                content: `
                    <p>Aquí tienes la síntesis completa de las respuestas para los tres tramos solicitados en los incisos <b>a)</b> y <b>b)</b>:</p>
                    <div class="formula-box" style="font-size: 0.95em;">
                        <b>1. DENTRO DEL CAMPO:</b><br>
                        &nbsp;&nbsp;• a) I_ind = <span class="res">0 A</span> | I_total = <span class="res">0,1 A (Horario)</span><br>
                        &nbsp;&nbsp;• b) F_ext = <span class="res">0 N</span><br><br>
                        <b>2. COMENZANDO A SALIR DEL CAMPO:</b><br>
                        &nbsp;&nbsp;• a) I_ind = <span class="res">0,01·v [A] (Sentido ANTIHORARIO)</span> | I_total = <span class="res">0,1 - 0,01·v [A]</span><br>
                        &nbsp;&nbsp;• b) F_ext = <span class="res">0,1 · (0,01·v - 0,1) î [N]</span><br><br>
                        <b>3. FUERA DEL CAMPO (YA SALIÓ):</b><br>
                        &nbsp;&nbsp;• a) I_ind = <span class="res">0 A</span> | I_total = <span class="res">0,1 A (Horario)</span><br>
                        &nbsp;&nbsp;• b) F_ext = <span class="res">0 N</span>
                    </div>
                    <div class="tip-box">
                        <h4>🎯 ¡Ponlo a prueba!</h4>
                        Vuelve a la pestaña <b>"Simulación Interactiva"</b>, deja los valores por defecto (L = 0,10 m, N = 10, B = 0,1 T) y prueba cambiar la velocidad entre <b>v = 5 m/s</b>, <b>v = 10 m/s</b> y <b>v = 15 m/s</b> para verificar en vivo cómo cambian la corriente neta y el sentido de la flecha verde <b>Fext</b>.
                    </div>
                `
            }
        ];

        let currentStep = 0;

        function renderStep() {
            const step = stepsData[currentStep];
            document.getElementById('stepBadge').innerText = `Paso ${currentStep + 1} de ${stepsData.length}`;
            document.getElementById('stepTitle').innerText = step.title;
            document.getElementById('stepBody').innerHTML = step.content;

            document.getElementById('btnPrevStep').disabled = (currentStep === 0);
            const btnNext = document.getElementById('btnNextStep');
            if (currentStep === stepsData.length - 1) {
                btnNext.innerText = "✔ Finalizado";
                btnNext.disabled = true;
            } else {
                btnNext.innerText = "Paso Siguiente ➡";
                btnNext.disabled = false;
            }

            const dotsContainer = document.getElementById('stepDotsContainer');
            dotsContainer.innerHTML = '';
            stepsData.forEach((_, idx) => {
                const dot = document.createElement('div');
                dot.className = 'step-dot' + (idx === currentStep ? ' active' : (idx < currentStep ? ' completed' : ''));
                dot.innerText = idx + 1;
                dot.title = `Ir al paso ${idx + 1}`;
                dot.onclick = () => {
                    currentStep = idx;
                    renderStep();
                };
                dotsContainer.appendChild(dot);
            });
        }

        function changeStep(delta) {
            const next = currentStep + delta;
            if (next >= 0 && next < stepsData.length) {
                currentStep = next;
                renderStep();
            }
        }

        // --- SISTEMA FÍSICO Y VARIABLES (SIMULACIÓN) ---
        const canvas = document.getElementById('simCanvas');
        const ctx = canvas.getContext('2d');
        const pixelsPerMeter = 1000; 
        
        const B_startX = 0.3;
        const B_endX = 0.6;
        const Epila = 1;  
        const R_res = 10; 

        let params = {
            size: 0.10,
            N: 10,
            v: 5,
            B: 0.1,
            dir: 'z_out'
        };

        let cx = 0.1; 
        let isPlaying = true;
        let lastTime = 0;

        const ui = {
            sizeSlider: document.getElementById('sizeSlider'),
            sizeVal: document.getElementById('sizeVal'),
            nSlider: document.getElementById('nSlider'),
            nVal: document.getElementById('nVal'),
            vSlider: document.getElementById('vSlider'),
            vVal: document.getElementById('vVal'),
            bSlider: document.getElementById('bSlider'),
            bVal: document.getElementById('bVal'),
            dirSelect: document.getElementById('dirSelect'),
            btnPlay: document.getElementById('btnPlay'),
            btnReset: document.getElementById('btnReset'),
            faseActual: document.getElementById('faseActual'),
            mathDetails: document.getElementById('mathDetails'),
            explanationText: document.getElementById('explanationText')
        };

        function updateParams() {
            params.size = parseFloat(ui.sizeSlider.value);
            params.N = parseInt(ui.nSlider.value);
            params.v = parseFloat(ui.vSlider.value);
            params.B = parseFloat(ui.bSlider.value);
            params.dir = ui.dirSelect.value;
            
            ui.sizeVal.innerText = params.size.toFixed(2) + " m";
            ui.nVal.innerText = params.N;
            ui.vVal.innerText = params.v + " m/s";
            ui.bVal.innerText = params.B.toFixed(2) + " T";
            
            updatePhysics();
            draw();
        }

        ui.sizeSlider.addEventListener('input', updateParams);
        ui.nSlider.addEventListener('input', updateParams);
        ui.vSlider.addEventListener('input', updateParams);
        ui.bSlider.addEventListener('input', updateParams);
        ui.dirSelect.addEventListener('change', updateParams);

        ui.btnPlay.addEventListener('click', () => {
            isPlaying = !isPlaying;
            ui.btnPlay.innerText = isPlaying ? "Pausar" : "Reanudar";
        });

        ui.btnReset.addEventListener('click', () => {
            cx = 0.05; 
            updatePhysics();
            draw();
        });

        function calculatePhysics() {
            let state = '';
            let ext = params.size / 2; 
            let leftEdge = cx - ext;
            let rightEdge = cx + ext;

            let Leff = params.size; 
            let dAdt = 0;           

            if (rightEdge < B_startX) {
                state = 'afuera_pre';
            } else if (leftEdge > B_endX) {
                state = 'afuera_post';
            } else if (rightEdge >= B_startX && leftEdge <= B_startX) {
                state = 'ingresando';
                dAdt = Leff * params.v; 
            } else if (rightEdge >= B_endX && leftEdge <= B_endX) {
                state = 'saliendo';
                dAdt = -Leff * params.v; 
            } else if (leftEdge >= B_startX && rightEdge <= B_endX) {
                state = 'adentro';
            }

            let Eind_cw = 0; 
            let isZFlux = (params.dir === 'z_out' || params.dir === 'z_in');
            let Bz = 0;
            if (params.dir === 'z_out') Bz = params.B;
            if (params.dir === 'z_in') Bz = -params.B;

            if (isZFlux && (state === 'ingresando' || state === 'saliendo')) {
                Eind_cw = params.N * Bz * dAdt;
            }

            let I = (Epila + Eind_cw) / R_res; 
            let Fx = 0; 
            
            if (isZFlux && Leff > 0) {
                if (state === 'ingresando') {
                    Fx = - I * Leff * Bz * params.N; 
                } 
                else if (state === 'saliendo') {
                    Fx = I * Leff * Bz * params.N;
                }
            }

            let Fext = -Fx;

            return { state, dAdt, Leff, Eind: Eind_cw, I, Fm: Fx, Fext };
        }

        function update(time) {
            if (!lastTime) lastTime = time;
            const dt = (time - lastTime) / 1000;
            lastTime = time;

            if (isPlaying) {
                cx += params.v * dt * 0.005; 
                if (cx > 0.85) cx = 0.05; 
                updatePhysics();
            }
            draw();
            requestAnimationFrame(update);
        }

        function draw() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            const cy = 175;
            
            const pxStartX = B_startX * pixelsPerMeter;
            const pxWidth = (B_endX - B_startX) * pixelsPerMeter;
            ctx.fillStyle = params.B > 0 ? '#e8f4f8' : '#fff';
            if (params.B > 0) ctx.fillRect(pxStartX, 20, pxWidth, 310);
            
            ctx.fillStyle = '#2980b9'; ctx.strokeStyle = '#2980b9'; ctx.lineWidth = 2;
            let spacing = 40;
            
            if (params.B > 0) {
                for (let x = pxStartX + 20; x < pxStartX + pxWidth; x += spacing) {
                    for (let y = 50; y < 300; y += spacing) {
                        ctx.beginPath();
                        if (params.dir === 'z_out') {
                            ctx.arc(x, y, 2, 0, Math.PI * 2); ctx.fill();
                            ctx.beginPath(); ctx.arc(x, y, 6, 0, Math.PI * 2); ctx.stroke();
                        } else if (params.dir === 'z_in') {
                            ctx.moveTo(x-5, y-5); ctx.lineTo(x+5, y+5);
                            ctx.moveTo(x+5, y-5); ctx.lineTo(x-5, y+5);
                            ctx.stroke();
                        } else if (params.dir === 'x') {
                            drawArrowDir(ctx, x-10, y, x+10, y);
                        } else if (params.dir === 'y') {
                            drawArrowDir(ctx, x, y+10, x, y-10);
                        }
                    }
                }
            }

            ctx.font = 'bold 16px Arial';
            let dirText = params.dir === 'z_out' ? '⊙ Saliente (+Z)' : params.dir === 'z_in' ? '⊗ Entrante (-Z)' : params.dir === 'x' ? '→ Derecha (+X)' : '↑ Arriba (+Y)';
            ctx.fillText(`B = ${params.B}T ${dirText}`, pxStartX + 10, 40);

            const p = calculatePhysics();
            const pxCx = cx * pixelsPerMeter;
            const pxSize = params.size * pixelsPerMeter;
            
            ctx.strokeStyle = '#c0392b'; ctx.lineWidth = 4;
            
            const left = pxCx - pxSize/2; 
            const right = pxCx + pxSize/2;
            const top = cy - pxSize/2; 
            const bot = cy + pxSize/2;
            
            ctx.beginPath();
            ctx.moveTo(left, top); ctx.lineTo(right, top); 
            ctx.lineTo(right, bot); 
            ctx.lineTo(left, bot); 
            ctx.lineTo(left, cy + 15); 
            ctx.stroke();
            
            ctx.beginPath();
            ctx.moveTo(left, cy - 15); ctx.lineTo(left, top); 
            ctx.stroke();
            
            drawBattery(left, cy);
            drawCurrentArrows(pxCx, cy, pxSize, p.I);

            if ((p.state === 'ingresando' || p.state === 'saliendo') && Math.abs(p.Fm) > 0.001) {
                let fxX = p.state === 'ingresando' ? pxCx + pxSize/2 : pxCx - pxSize/2;
                
                ctx.strokeStyle = '#2980b9'; ctx.fillStyle = '#2980b9';
                let fmPx = p.Fm > 0 ? 50 : -50;
                drawArrowDir(ctx, fxX, cy, fxX + fmPx, cy);
                ctx.fillText('Fm', fxX + fmPx, cy - 10);

                ctx.strokeStyle = '#27ae60'; ctx.fillStyle = '#27ae60';
                let fextPx = p.Fext > 0 ? 50 : -50;
                let extPoint = p.state === 'ingresando' ? pxCx - pxSize : pxCx + pxSize; 
                drawArrowDir(ctx, extPoint, cy, extPoint + fextPx, cy);
                ctx.fillText('Fext', extPoint + fextPx, cy - 10);
            }
        }

        function drawBattery(x, y) {
            ctx.strokeStyle = '#000'; ctx.lineWidth = 3;
            ctx.beginPath(); ctx.moveTo(x - 12, y - 10); ctx.lineTo(x + 12, y - 10); ctx.stroke();
            ctx.lineWidth = 5;
            ctx.beginPath(); ctx.moveTo(x - 7, y + 10); ctx.lineTo(x + 7, y + 10); ctx.stroke();
            ctx.fillStyle = '#000'; ctx.font = '12px Arial'; ctx.fillText('1V', x - 25, y + 4);
        }

        function drawCurrentArrows(x, y, size, I) {
            if (Math.abs(I) < 0.001) return;
            ctx.fillStyle = '#e67e22'; ctx.font = 'bold 14px Arial';
            let off = size/2;
            if (I > 0) { 
                ctx.fillText('I →', x - 10, y - off - 10);
                ctx.fillText('↓ I', x + off + 10, y + 5);
            } else { 
                ctx.fillText('← I', x - 10, y - off - 10);
                ctx.fillText('I ↑', x + off + 10, y + 5);
            }
        }

        function drawArrowDir(context, fromx, fromy, tox, toy) {
            const headlen = 8;
            const dx = tox - fromx; const dy = toy - fromy;
            const angle = Math.atan2(dy, dx);
            context.beginPath(); context.moveTo(fromx, fromy); context.lineTo(tox, toy);
            context.lineTo(tox - headlen * Math.cos(angle - Math.PI/6), toy - headlen * Math.sin(angle - Math.PI/6));
            context.moveTo(tox, toy);
            context.lineTo(tox - headlen * Math.cos(angle + Math.PI/6), toy - headlen * Math.sin(angle + Math.PI/6));
            context.stroke();
        }

        function updatePhysics() {
            const p = calculatePhysics();
            
            ui.faseActual.innerText = p.state.replace('_pre', '').replace('_post', '').toUpperCase();
            ui.faseActual.style.backgroundColor = (p.state === 'adentro') ? '#1a5276' : 
                                                  (p.state === 'ingresando' || p.state === 'saliendo') ? '#e67e22' : '#7f8c8d';

            let isZFlux = (params.dir === 'z_out' || params.dir === 'z_in');
            
            let sentidoInducidoText = "Nulo (sin variación de flujo)";
            if (isZFlux && (p.state === 'ingresando' || p.state === 'saliendo')) {
                if (params.dir === 'z_out') {
                    if (p.state === 'ingresando') {
                        sentidoInducidoText = "Anti-horario (opone aumento de flujo saliente)";
                    } else {
                        sentidoInducidoText = "Horario (opone disminución de flujo saliente)";
                    }
                } else if (params.dir === 'z_in') {
                    if (p.state === 'ingresando') {
                        sentidoInducidoText = "Horario (opone aumento de flujo entrante)";
                    } else {
                        sentidoInducidoText = "Anti-horario (opone disminución de flujo entrante)";
                    }
                }
            }

            let dirI = p.I > 0 ? "(Horario)" : (p.I < 0 ? "(Anti-horario)" : "");
            
            let mathHTML = ``;
            let expText = ``;

            if (!isZFlux) {
                mathHTML = `
                    <b>Campo B paralelo al área:</b> θ = 90° <br>
                    <b>Flujo Magnético (Φ):</b> <span class="highlight">0.00 Wb</span><br>
                    <b>Fem Inducida (ε<sub>ind</sub>):</b> <b>0.00 V</b><br>
                    <b>Sentido Corriente Inducida:</b> <b>Nulo</b><br>
                    <b>Corriente Total (I):</b> <span class="highlight">${p.I.toFixed(2)} A</span> <b>${dirI}</b><br>
                    <b>Fuerza Magnética (F<sub>m</sub>):</b> <span class="highlight">0.0000 N</span><br>
                `;
                expText = `Al estar el campo B alineado en X o Y, no hay líneas de campo atravesando la superficie. No hay inducción.`;
            } 
            else if (p.state === 'afuera_pre' || p.state === 'afuera_post' || p.state === 'adentro') {
                mathHTML = `
                    <b>Flujo Magnético (Φ):</b> <b>Constante</b><br>
                    <b>Variación (dΦ/dt):</b> <b>0.00 Wb/s</b><br>
                    <b>Fem Inducida (ε<sub>ind</sub>):</b> <b>0.00 V</b><br>
                    <b>Sentido Corriente Inducida:</b> <b>Nulo</b><br>
                    <b>Corriente Total (I):</b> <span class="highlight">${Math.abs(p.I).toFixed(3)} A</span> <b>${dirI}</b><br>
                    <b>Fuerza Magnética (F<sub>m</sub>):</b> <span class="highlight">0.0000 N</span><br>
                    <b>Fuerza Externa (F<sub>ext</sub>):</b> <span class="force-highlight">0.0000 N</span>
                `;
                expText = p.state === 'adentro' ? `Estando totalmente adentro, el flujo es constante (dΦ/dt = 0). Sin variación, no hay corriente inducida.` : `La espira está fuera del campo. No hay flujo magnético.`;
            } 
            else {
                let faseTxt = p.state === 'ingresando' ? 'aumenta' : 'disminuye';
                mathHTML = `
                    <b>Lado activo (L):</b> <b>${p.Leff.toFixed(3)} m</b><br>
                    <b>Flujo (Φ):</b> <b>${faseTxt.toUpperCase()}</b><br>
                    <b>Fem Inducida (ε<sub>ind</sub>):</b> <b style="color:#f1c40f;">${Math.abs(p.Eind).toFixed(2)} V</b><br>
                    <b>Sentido Inducido (Lenz):</b> <b style="color:#00d2d3;">${sentidoInducidoText}</b><br>
                    <b>Corriente Neta (I):</b> <span class="highlight">${Math.abs(p.I).toFixed(3)} A</span> <b>${dirI}</b><br>
                    <b>Fuerza Magnética (F<sub>m</sub>):</b> <span class="highlight">${Math.abs(p.Fm).toFixed(4)} N</span><br>
                    <b>Fuerza Externa (F<sub>ext</sub>):</b> <span class="force-highlight">${Math.abs(p.Fext).toFixed(4)} N</span>
                `;
                
                let dirExt = p.Fext > 0 ? "la DERECHA" : "la IZQUIERDA";
                if (Math.abs(p.Fext) < 0.0001) dirExt = "ningún lado (F=0)";
                
                expText = `Al ${p.state}, el flujo ${faseTxt}. Por Ley de Lenz, la corriente inducida circula en sentido <b>${sentidoInducidoText}</b> generando un freno de <b>${Math.abs(p.Fm).toFixed(4)} N</b>. Debes aplicar <b>Fext</b> hacia ${dirExt}.`;
            }
            
            ui.mathDetails.innerHTML = mathHTML;
            ui.explanationText.innerHTML = `<strong>Análisis Físico:</strong> ${expText}`;
        }

        // --- INIT ---
        renderStep();
        updateParams();
        requestAnimationFrame(update);

    </script>
</body>
</html>
"""

    components.html(
        html_induccion,
        height=1150,
        scrolling=True
    )

# ==========================================================
# MÓDULO 2: CIRCUITOS ELÉCTRICOS (LEYES DE KIRCHHOFF)
# ==========================================================
elif modulo_elegido == "🔌 Circuitos Eléctricos (Kirchhoff)":

    st.markdown(
        """
        Análisis de circuitos de corriente continua de dos mallas mediante las **Leyes de Kirchhoff**.
        Explore el flujo de corrientes en la simulación interactiva o siga la resolución guiada paso a paso para calcular $V_1$, $I_2$ e $I_3$.
        """
    )

    html_circuitos = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        :root {
            --bg-color: #f0f2f5;
            --panel-bg: #ffffff;
            --text-color: #333333;
            --primary: #1a5276;
            --secondary: #2980b9;
            --accent: #e67e22;
            --danger: #c0392b;
            --success: #27ae60;
            --border-radius: 10px;
        }

        body {
            font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            margin: 0;
            padding: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        .tab-container { width: 100%; max-width: 1250px; margin-bottom: 20px; }
        .tabs { display: flex; gap: 5px; border-bottom: 2px solid var(--secondary); flex-wrap: wrap; }
        .tab-btn {
            background-color: #e1e8ed; color: var(--text-color);
            border: none; padding: 12px 24px; font-size: 16px; font-weight: bold;
            cursor: pointer; border-radius: 8px 8px 0 0;
            transition: all 0.3s;
        }
        .tab-btn:hover { background-color: #d1d8dd; }
        .tab-btn.active { background-color: var(--secondary); color: white; }
        
        .tab-content { display: none; padding: 20px 0; }
        .tab-content.active { display: flex; }

        .sim-layout {
            display: flex; flex-direction: row; gap: 20px; width: 100%;
            justify-content: center; flex-wrap: wrap;
        }

        .left-col { display: flex; flex-direction: column; gap: 15px; flex: 1; max-width: 780px; }
        .right-col { display: flex; flex-direction: column; gap: 15px; width: 460px; }

        canvas {
            background-color: #fff; border-radius: var(--border-radius);
            box-shadow: 0 4px 10px rgba(0,0,0,0.1); border: 1px solid #ddd; width: 100%;
        }

        .panel {
            background: var(--panel-bg); padding: 20px; border-radius: var(--border-radius);
            box-shadow: 0 4px 10px rgba(0,0,0,0.1); display: flex; flex-direction: column; gap: 12px;
        }

        .panel h2 { margin-top: 0; color: var(--primary); border-bottom: 2px solid var(--secondary); padding-bottom: 5px; font-size: 1.2em; }

        .control-group { display: flex; flex-direction: column; gap: 5px; margin-bottom: 8px; }
        .control-group label { font-weight: bold; font-size: 0.9em; display: flex; justify-content: space-between; }
        .control-group input[type="range"] { padding: 3px; cursor: pointer; }
        .control-row { display: flex; gap: 15px; flex-wrap: wrap; }
        .control-row > div { flex: 1; min-width: 180px; }

        .btn-row { display: flex; gap: 10px; margin-top: 8px; }
        button.action-btn {
            background-color: var(--secondary); color: white; border: none;
            padding: 10px 16px; border-radius: 5px; cursor: pointer; font-weight: bold; flex: 1;
            font-size: 0.95em; transition: background-color 0.2s;
        }
        button.action-btn:hover:not(:disabled) { background-color: var(--primary); }
        button.action-btn:disabled { background-color: #bdc3c7; cursor: not-allowed; }
        button#btnResetCircuit { background-color: #e67e22; }
        button#btnResetCircuit:hover { background-color: #d35400; }

        .status-badge {
            display: inline-block; padding: 5px 10px; border-radius: 4px;
            color: white; font-weight: bold; text-transform: uppercase; font-size: 0.85em;
            background-color: var(--primary); text-align: center;
        }

        .math-block {
            background: #1a252c; 
            color: #ecf0f1;
            padding: 15px; 
            border-left: 5px solid var(--accent);
            border-radius: 6px; 
            font-family: "Courier New", Courier, monospace; 
            font-size: 0.94em; 
            line-height: 1.68;
        }
        .math-block b { color: #66fcf1; }
        .highlight { font-weight: bold; color: #ff6b81; }
        .force-highlight { font-weight: bold; color: #2ed573; }
        .warn-highlight { font-weight: bold; color: #f1c40f; }

        .theory-content { background: white; padding: 30px; border-radius: var(--border-radius); box-shadow: 0 4px 10px rgba(0,0,0,0.1); width: 100%; line-height: 1.6; font-size: 1.05em; }
        .theory-content h3 { color: var(--secondary); border-bottom: 1px solid #eee; padding-bottom: 5px; }
        .theory-content ul { padding-left: 20px; }

        /* Stepper UI */
        .step-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px solid #eee;
            padding-bottom: 12px;
            margin-bottom: 15px;
            flex-wrap: wrap;
            gap: 10px;
        }
        .step-dots { display: flex; gap: 8px; flex-wrap: wrap; }
        .step-dot {
            width: 32px; height: 32px; border-radius: 50%;
            background: #e1e8ed; color: #333; font-weight: bold;
            display: flex; align-items: center; justify-content: center;
            cursor: pointer; border: 2px solid transparent;
            transition: all 0.2s; font-size: 0.9em;
        }
        .step-dot:hover { background: #d0d7de; }
        .step-dot.active {
            background: var(--secondary); color: white;
            border-color: var(--primary); transform: scale(1.1);
        }
        .step-dot.completed {
            background: #d4efdf; color: var(--success); border-color: var(--success);
        }

        .formula-box {
            background: #1a252c; color: #ffffff;
            padding: 18px; border-radius: 8px;
            font-family: "Courier New", Courier, monospace;
            font-size: 1.02em; line-height: 1.7;
            margin: 15px 0; border-left: 5px solid #66fcf1;
        }
        .formula-box span.var { color: #66fcf1; font-weight: bold; }
        .formula-box span.res { color: #2ed573; font-weight: bold; font-size: 1.08em; }
        .formula-box span.warn { color: #f1c40f; font-weight: bold; }

        .pedagogical-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 15px;
            margin-top: 15px;
        }
        .tip-box {
            background: #fef9e7; border-left: 5px solid #f1c40f;
            padding: 15px; border-radius: 6px; font-size: 0.95em;
        }
        .tip-box h4 { margin: 0 0 8px 0; color: #b7950b; }

        .reminder-box {
            background: #ebf5fb; border-left: 5px solid #2980b9;
            padding: 15px; border-radius: 6px; font-size: 0.95em;
        }
        .reminder-box h4 { margin: 0 0 8px 0; color: #1a5276; }

        .caution-box {
            background: #fdedec; border-left: 5px solid #e74c3c;
            padding: 15px; border-radius: 6px; font-size: 0.95em; margin-top: 15px;
        }
        .caution-box h4 { margin: 0 0 8px 0; color: #922b21; }
    </style>
</head>
<body>

    <div class="tab-container">
        <div class="tabs">
            <button class="tab-btn active" onclick="openTabCircuit(event, 'simCircuit')">Simulación Interactiva</button>
            <button class="tab-btn" onclick="openTabCircuit(event, 'pasosCircuit')">Resolución Paso a Paso</button>
            <button class="tab-btn" onclick="openTabCircuit(event, 'teoriaCircuit')">Resumen Teórico</button>
        </div>

        <!-- PESTAÑA 1: SIMULACIÓN INTERACTIVA -->
        <div id="simCircuit" class="tab-content active sim-layout">
            <div class="left-col">
                <canvas id="circuitCanvas" width="780" height="430"></canvas>

                <div class="panel">
                    <h2>Parámetros del Circuito</h2>
                    <div class="control-row">
                        <div class="control-group">
                            <label>Corriente Rama Izquierda (I₁): <span id="i1Val">2.0 A</span></label>
                            <input type="range" id="i1Slider" min="0.5" max="5.0" step="0.5" value="2.0">
                        </div>
                        <div class="control-group">
                            <label>Fuente Derecha (V₂): <span id="v2Val">21 V</span></label>
                            <input type="range" id="v2Slider" min="0" max="40" step="1" value="21">
                        </div>
                    </div>
                    <div class="control-row">
                        <div class="control-group">
                            <label>Resistencia R₁: <span id="r1Val">12 Ω</span></label>
                            <input type="range" id="r1Slider" min="2" max="24" step="1" value="12">
                        </div>
                        <div class="control-group">
                            <label>Resistencia R₂: <span id="r2Val">6 Ω</span></label>
                            <input type="range" id="r2Slider" min="2" max="20" step="1" value="6">
                        </div>
                        <div class="control-group">
                            <label>Resistencia R₃: <span id="r3Val">5 Ω</span></label>
                            <input type="range" id="r3Slider" min="1" max="15" step="1" value="5">
                        </div>
                    </div>
                    <div class="btn-row">
                        <button id="btnToggleAnim" class="action-btn">Pausar Flujo</button>
                        <button id="btnResetCircuit" class="action-btn">Restaurar Valores del Ejercicio</button>
                    </div>
                </div>
            </div>

            <div class="right-col">
                <div class="panel" style="flex-grow: 1;">
                    <h2>Cálculo en Tiempo Real (Kirchhoff)</h2>
                    <div style="display:flex; justify-content: space-between; align-items: center;">
                        <span>Incógnitas calculadas:</span>
                        <span class="status-badge" style="background-color: #27ae60;">V₁ , I₂ , I₃</span>
                    </div>
                    <div class="math-block" id="circuitMathDetails">
                        <!-- Actualizado por JS -->
                    </div>
                    <div id="circuitExplanation" style="font-size: 0.9em; color: #333; margin-top: 5px; background: #ebf5fb; padding: 12px; border-radius: 5px; border-left: 4px solid var(--secondary); font-weight: bold;">
                        <!-- Explicación física -->
                    </div>
                </div>
            </div>
        </div>

        <!-- PESTAÑA 2: RESOLUCIÓN PASO A PASO -->
        <div id="pasosCircuit" class="tab-content">
            <div class="theory-content">
                <div class="step-header">
                    <div>
                        <span id="cStepBadge" class="status-badge" style="background-color: var(--secondary);">Paso 1 de 7</span>
                        <h2 id="cStepTitle" style="margin: 8px 0 0 0; color: var(--primary);">Título del paso</h2>
                    </div>
                    <div class="step-dots" id="cStepDotsContainer">
                        <!-- Botones 1..7 generados por JS -->
                    </div>
                </div>

                <div id="cStepBody">
                    <!-- Contenido dinámico -->
                </div>

                <div class="btn-row" style="margin-top: 25px; border-top: 1px solid #eee; padding-top: 15px;">
                    <button id="btnCPrevStep" class="action-btn" style="background-color: #7f8c8d;" onclick="changeCStep(-1)">⬅ Paso Anterior</button>
                    <button id="btnCNextStep" class="action-btn" onclick="changeCStep(1)">Paso Siguiente ➡</button>
                </div>
            </div>
        </div>

        <!-- PESTAÑA 3: RESUMEN TEÓRICO -->
        <div id="teoriaCircuit" class="tab-content">
            <div class="theory-content">
                <h2>Resumen Teórico: Leyes de Kirchhoff y Análisis de Mallas</h2>

                <h3>1. Topología de un Circuito</h3>
                <ul>
                    <li><b>Nodo:</b> Punto de unión donde concurren tres o más conductores (en nuestro circuito: el nodo superior A y el nodo inferior B).</li>
                    <li><b>Rama:</b> Trayectoria comprendida entre dos nodos consecutivos por la cual circula una única corriente. Este circuito posee <b>3 ramas</b> (izquierda con $I_1$, central con $I_2$, derecha con $I_3$).</li>
                    <li><b>Malla:</b> Cualquier trayectoria cerrada dentro del circuito que no pasa dos veces por el mismo nodo.</li>
                </ul>

                <h3>2. Primera Ley de Kirchhoff (Ley de Nodos)</h3>
                <p>Es consecuencia directa del <b>principio de conservación de la carga eléctrica</b>: la carga no se crea ni se destruye en un nodo.</p>
                <p><b>Σ I<sub>entran</sub> = Σ I<sub>salen</sub></b></p>

                <h3>3. Segunda Ley de Kirchhoff (Ley de Mallas)</h3>
                <p>Es consecuencia del <b>principio de conservación de la energía</b> (el campo electrostático es conservativo): la suma algebraica de las diferencias de potencial a lo largo de cualquier trayectoria cerrada es nula.</p>
                <p><b>Σ ΔV = 0</b></p>

                <h3>4. Convención de Signos al Recorrer una Malla</h3>
                <ul>
                    <li><b>Fuente de FEM (ε o V):</b> Si se atraviesa de <b>- a +</b> (de placa corta a placa larga), el potencial aumenta (<b>+V</b>). Si se atraviesa de <b>+ a -</b>, el potencial disminuye (<b>-V</b>).</li>
                    <li><b>Resistor (R):</b> Si se recorre <b>en el mismo sentido</b> que la corriente asignada, hay una caída de potencial (<b>-I·R</b>). Si se recorre <b>en sentido opuesto</b> a la corriente asignada, el potencial sube (<b>+I·R</b>).</li>
                </ul>

                <h3>5. ¿Qué significa obtener una corriente negativa?</h3>
                <p>Si al resolver el sistema de ecuaciones una corriente resulta con signo negativo (por ejemplo, $I_2 &lt; 0$), el valor numérico es correcto, pero indica que el <b>sentido real de circulación</b> de la corriente física es opuesto al sentido de la flecha dibujada inicialmente.</p>
            </div>
        </div>
    </div>

    <script>
        // --- GESTIÓN DE PESTAÑAS ---
        function openTabCircuit(evt, tabName) {
            let i, tabcontent, tablinks;
            tabcontent = document.getElementsByClassName("tab-content");
            for (i = 0; i < tabcontent.length; i++) tabcontent[i].style.display = "none";
            tablinks = document.getElementsByClassName("tab-btn");
            for (i = 0; i < tablinks.length; i++) tablinks[i].className = tablinks[i].className.replace(" active", "");
            document.getElementById(tabName).style.display = "flex";
            evt.currentTarget.className += " active";
        }

        // --- RESOLUCIÓN PASO A PASO ---
        const circuitStepsData = [
            {
                title: "Identificación de Datos, Nodos, Ramas y Polaridades",
                content: `
                    <p>Observamos atentamente el esquema del circuito dado para registrar los datos conocidos, las incógnitas y la polaridad de cada fuente:</p>
                    <div class="formula-box">
                        • <span class="var">Rama Izquierda:</span> Fuente <b>V₁</b> (incógnita, <b>+ arriba / - abajo</b>), resistor <b>R₁ = 12 Ω</b> y corriente conocida <b>I₁ = 2 A</b> entrando al nodo superior.<br>
                        • <span class="var">Rama Central:</span> Resistor <b>R₂ = 6 Ω</b> y corriente <b>I₂</b> (incógnita) apuntando hacia arriba.<br>
                        • <span class="var">Rama Derecha:</span> Corriente <b>I₃</b> (incógnita) saliendo hacia la derecha, fuente <b>V₂ = 21 V</b> (<span class="warn">- arriba / + abajo</span>) y resistor <b>R₃ = 5 Ω</b>.<br><br>
                        <span class="var">Objetivo:</span> Hallar <span class="res">V₁</span>, <span class="res">I₂</span> e <span class="res">I₃</span>.
                    </div>
                    <div class="caution-box">
                        <h4>⚠️ ¡Atención a la polaridad de V₂ = 21 V!</h4>
                        Fíjate bien en el dibujo de la rama derecha: la batería <b>V₂</b> tiene el signo <b>menos (-) arriba</b> (placa corta) y el signo <b>más (+) abajo</b> (placa larga). Está invertida respecto a V₁. Confundir su polaridad cambiaría todo el resultado.
                    </div>
                `
            },
            {
                title: "Paso 1: Primera Ley de Kirchhoff (Ley de Nodos)",
                content: `
                    <p>Aplicamos conservación de la carga en el <b>nodo superior central (Nodo A)</b>, donde se unen las tres ramas:</p>
                    <div class="formula-box">
                        <span class="var">Ley de Nodos:</span> Σ I_entran = Σ I_salen<br><br>
                        • Corrientes que <b>entran</b> al nodo superior: <b>I₁</b> e <b>I₂</b><br>
                        • Corrientes que <b>salen</b> del nodo superior: <b>I₃</b><br><br>
                        &nbsp;&nbsp;&nbsp;I₁ + I₂ = I₃<br>
                        Como sabemos que <b>I₁ = 2 A</b>:<br>
                        &nbsp;&nbsp;&nbsp;<span class="res">2 + I₂ = I₃</span>   &nbsp;&nbsp;<i>(Ecuación 1)</i>
                    </div>
                    <div class="pedagogical-grid">
                        <div class="tip-box">
                            <h4>💡 Tip Pedagógico</h4>
                            Siempre escribe primero la ecuación de nodos para expresar una corriente en función de las demás. Aquí, reemplazar <b>I₃ = 2 + I₂</b> nos permitirá reducir el problema a una sola incógnita en la malla derecha.
                        </div>
                        <div class="reminder-box">
                            <h4>📘 Recordatorio Teórico</h4>
                            El nodo inferior entrega exactamente la misma ecuación (<b>I₃ = I₁ + I₂</b>), por lo que en un circuito de 2 nodos solo existe <b>1 ecuación de nodos independiente</b>.
                        </div>
                    </div>
                `
            },
            {
                title: "Paso 2: Estrategia de Mallas (¿Por cuál malla empezar?)",
                content: `
                    <p>Tenemos 3 incógnitas (<b>V₁, I₂, I₃</b>) y 3 ecuaciones independientes (1 de nodos + 2 de mallas). Elegir bien el orden simplifica mucho el álgebra:</p>
                    <div class="formula-box">
                        • <span class="var">Malla Izquierda:</span> Contiene las incógnitas <b>V₁</b> e <b>I₂</b> (2 incógnitas).<br>
                        • <span class="var">Malla Derecha:</span> Contiene las incógnitas <b>I₂</b> e <b>I₃</b> (no aparece V₁).<br><br>
                        <span class="res">Estrategia óptima:</span> Resolvemos primero la <b>Malla Derecha</b> combinada con la Ecuación 1 para hallar <b>I₂</b> e <b>I₃</b>, y luego usamos la <b>Malla Izquierda</b> para despejar <b>V₁</b>.
                    </div>
                    <div class="reminder-box">
                        <h4>📘 Recordatorio Teórico (Regla de signos al recorrer una malla)</h4>
                        • <b>Resistor:</b> A favor de la corriente ⇒ <b>-I·R</b> | En contra de la corriente ⇒ <b>+I·R</b>.<br>
                        • <b>Fuente:</b> De (-) a (+) ⇒ <b>+V</b> | De (+) a (-) ⇒ <b>-V</b>.
                    </div>
                `
            },
            {
                title: "Paso 3: Planteo de la Segunda Ley de Kirchhoff en la Malla Derecha",
                content: `
                    <p>Recorremos la <b>Malla Derecha en sentido HORARIO</b>, partiendo desde el nodo inferior central:</p>
                    <div class="formula-box">
                        1. Subimos por la rama central atravesando <b>R₂ = 6 Ω</b> <i>a favor</i> de I₂:<br>
                        &nbsp;&nbsp;&nbsp;ΔV_R2 = <b>- 6 · I₂</b><br><br>
                        2. Cruzamos el cable superior hacia la derecha (cable ideal): <b>0 V</b><br><br>
                        3. Bajamos por la rama derecha atravesando <b>V₂ = 21 V</b> de <b>(-) a (+)</b>:<br>
                        &nbsp;&nbsp;&nbsp;ΔV_fuente2 = <b>+ 21 V</b><br><br>
                        4. Volvemos hacia la izquierda por abajo atravesando <b>R₃ = 5 Ω</b> <i>a favor</i> de I₃:<br>
                        &nbsp;&nbsp;&nbsp;ΔV_R3 = <b>- 5 · I₃</b><br><br>
                        <span class="var">Ecuación de Malla Derecha (ΣΔV = 0):</span><br>
                        &nbsp;&nbsp;&nbsp;<span class="res">- 6·I₂ + 21 - 5·I₃ = 0</span>  ⇒  <span class="res">6·I₂ + 5·I₃ = 21</span> &nbsp;&nbsp;<i>(Ecuación 2)</i>
                    </div>
                    <div class="tip-box">
                        <h4>💡 Tip Pedagógico</h4>
                        Observa que la corriente <b>I₃</b> sale hacia la derecha arriba, baja por la rama derecha y regresa hacia la izquierda por la rama inferior donde está <b>R₃</b>. Por eso, al recorrer el tramo inferior hacia la izquierda estamos yendo <i>a favor</i> de I₃.
                    </div>
                `
            },
            {
                title: "Paso 4: Cálculo de las corrientes I₂ e I₃",
                content: `
                    <p>Sustituimos la <b>Ecuación 1</b> (<i>I₃ = 2 + I₂</i>) dentro de la <b>Ecuación 2</b> (<i>6·I₂ + 5·I₃ = 21</i>):</p>
                    <div class="formula-box">
                        &nbsp;&nbsp;&nbsp;6·I₂ + 5·(2 + I₂) = 21<br>
                        &nbsp;&nbsp;&nbsp;6·I₂ + 10 + 5·I₂ = 21<br>
                        &nbsp;&nbsp;&nbsp;11·I₂ = 21 - 10<br>
                        &nbsp;&nbsp;&nbsp;11·I₂ = 11<br>
                        &nbsp;&nbsp;&nbsp;<span class="res">I₂ = 1 A</span> &nbsp;(sentido hacia arriba, coincide con la flecha)<br><br>
                        Ahora reemplazamos <b>I₂ = 1 A</b> en la Ecuación 1 para hallar <b>I₃</b>:<br>
                        &nbsp;&nbsp;&nbsp;I₃ = 2 A + 1 A<br>
                        &nbsp;&nbsp;&nbsp;<span class="res">I₃ = 3 A</span> &nbsp;(sentido horario / hacia la derecha arriba)
                    </div>
                    <div class="reminder-box">
                        <h4>📘 Interpretación Física</h4>
                        Como tanto <b>I₂</b> como <b>I₃</b> dieron valores positivos, los sentidos dibujados en el enunciado coinciden exactamente con el sentido real de circulación de la corriente convencional.
                    </div>
                `
            },
            {
                title: "Paso 5: Planteo de la Malla Izquierda y cálculo de V₁",
                content: `
                    <p>Ahora que conocemos <b>I₁ = 2 A</b> e <b>I₂ = 1 A</b>, recorremos la <b>Malla Izquierda en sentido HORARIO</b> partiendo desde la esquina inferior izquierda:</p>
                    <div class="formula-box">
                        1. Subimos por la rama izquierda atravesando <b>V₁</b> de <b>(-) a (+)</b>:<br>
                        &nbsp;&nbsp;&nbsp;ΔV_fuente1 = <b>+ V₁</b><br><br>
                        2. Seguimos subiendo atravesando <b>R₁ = 12 Ω</b> <i>a favor</i> de I₁ = 2 A:<br>
                        &nbsp;&nbsp;&nbsp;ΔV_R1 = - I₁ · R₁ = - (2 A) · (12 Ω) = <b>- 24 V</b><br><br>
                        3. Bajamos por la rama central atravesando <b>R₂ = 6 Ω</b> <i>EN CONTRA</i> de I₂ = 1 A:<br>
                        &nbsp;&nbsp;&nbsp;ΔV_R2 = + I₂ · R₂ = + (1 A) · (6 Ω) = <b>+ 6 V</b><br><br>
                        <span class="var">Ecuación de Malla Izquierda (ΣΔV = 0):</span><br>
                        &nbsp;&nbsp;&nbsp;V₁ - 24 + 6 = 0<br>
                        &nbsp;&nbsp;&nbsp;V₁ - 18 = 0  ⇒  <span class="res">V₁ = 18 V</span>
                    </div>
                    <div class="caution-box">
                        <h4>⚠️ ¡Cuidado con el signo en R₂!</h4>
                        Al bajar por la rama central en sentido horario, vas <b>hacia abajo</b>, mientras que la corriente <b>I₂</b> sube <b>hacia arriba</b>. Como recorres el resistor en contra de la corriente, el término es positivo (<b>+6 V</b>).
                    </div>
                `
            },
            {
                title: "Paso 6: Verificación por Malla Externa y Resumen Final",
                content: `
                    <p>Siempre es una excelente práctica verificar nuestros resultados recorriendo el contorno exterior completo (<b>Malla Externa</b> en sentido horario):</p>
                    <div class="formula-box">
                        <span class="var">Comprobación Malla Externa:</span><br>
                        &nbsp;&nbsp;&nbsp;+ V₁ - I₁·R₁ + V₂ - I₃·R₃ = 0<br>
                        &nbsp;&nbsp;&nbsp;+ 18 - (2)(12) + 21 - (3)(5) = 18 - 24 + 21 - 15 = 39 - 39 = <span class="res">0 V ✔</span><br><br>
                        <span class="var">RESULTADOS FINALES DEL EJERCICIO:</span><br>
                        &nbsp;&nbsp;• <span class="res">V₁ = 18 V</span><br>
                        &nbsp;&nbsp;• <span class="res">I₂ = 1 A</span> (hacia arriba)<br>
                        &nbsp;&nbsp;• <span class="res">I₃ = 3 A</span> (hacia la derecha / sentido horario)
                    </div>
                    <div class="tip-box">
                        <h4>🎯 ¡Experimenta en la Simulación!</h4>
                        Vuelve a la pestaña <b>"Simulación Interactiva"</b> y prueba bajar la fuente <b>V₂</b> por debajo de 12 V (por ejemplo a 5 V). Verás cómo <b>I₂</b> cambia de signo y las cargas animadas en la rama central invierten su sentido hacia abajo.
                    </div>
                `
            }
        ];

        let currentCStep = 0;

        function renderCStep() {
            const step = circuitStepsData[currentCStep];
            document.getElementById('cStepBadge').innerText = `Paso ${currentCStep + 1} de ${circuitStepsData.length}`;
            document.getElementById('cStepTitle').innerText = step.title;
            document.getElementById('cStepBody').innerHTML = step.content;

            document.getElementById('btnCPrevStep').disabled = (currentCStep === 0);
            const btnNext = document.getElementById('btnCNextStep');
            if (currentCStep === circuitStepsData.length - 1) {
                btnNext.innerText = "✔ Finalizado";
                btnNext.disabled = true;
            } else {
                btnNext.innerText = "Paso Siguiente ➡";
                btnNext.disabled = false;
            }

            const dotsContainer = document.getElementById('cStepDotsContainer');
            dotsContainer.innerHTML = '';
            circuitStepsData.forEach((_, idx) => {
                const dot = document.createElement('div');
                dot.className = 'step-dot' + (idx === currentCStep ? ' active' : (idx < currentCStep ? ' completed' : ''));
                dot.innerText = idx + 1;
                dot.title = `Ir al paso ${idx + 1}`;
                dot.onclick = () => {
                    currentCStep = idx;
                    renderCStep();
                };
                dotsContainer.appendChild(dot);
            });
        }

        function changeCStep(delta) {
            const next = currentCStep + delta;
            if (next >= 0 && next < circuitStepsData.length) {
                currentCStep = next;
                renderCStep();
            }
        }

        // --- SIMULACIÓN INTERACTIVA DEL CIRCUITO ---
        const cCanvas = document.getElementById('circuitCanvas');
        const cCtx = cCanvas.getContext('2d');

        let cParams = {
            I1: 2.0,
            V2: 21,
            R1: 12,
            R2: 6,
            R3: 5
        };

        let animRunning = true;
        let animPhase = 0;
        let lastCTime = 0;

        const cUi = {
            i1Slider: document.getElementById('i1Slider'),
            i1Val: document.getElementById('i1Val'),
            v2Slider: document.getElementById('v2Slider'),
            v2Val: document.getElementById('v2Val'),
            r1Slider: document.getElementById('r1Slider'),
            r1Val: document.getElementById('r1Val'),
            r2Slider: document.getElementById('r2Slider'),
            r2Val: document.getElementById('r2Val'),
            r3Slider: document.getElementById('r3Slider'),
            r3Val: document.getElementById('r3Val'),
            btnToggleAnim: document.getElementById('btnToggleAnim'),
            btnResetCircuit: document.getElementById('btnResetCircuit'),
            mathDetails: document.getElementById('circuitMathDetails'),
            explanation: document.getElementById('circuitExplanation')
        };

        function solveCircuit() {
            // Nodo A: I1 + I2 = I3  => I3 = I1 + I2
            // Malla Derecha (horaria): -I2*R2 + V2 - I3*R3 = 0
            // -I2*R2 + V2 - (I1 + I2)*R3 = 0
            // V2 - I1*R3 = I2*(R2 + R3)
            const I2 = (cParams.V2 - cParams.I1 * cParams.R3) / (cParams.R2 + cParams.R3);
            const I3 = cParams.I1 + I2;
            // Malla Izquierda (horaria): +V1 - I1*R1 + I2*R2 = 0
            const V1 = cParams.I1 * cParams.R1 - I2 * cParams.R2;

            const P_fuentes = V1 * cParams.I1 + cParams.V2 * I3;
            const P_resistores = (cParams.I1 ** 2) * cParams.R1 + (I2 ** 2) * cParams.R2 + (I3 ** 2) * cParams.R3;

            return { I2, I3, V1, P_fuentes, P_resistores };
        }

        function updateCircuitParams() {
            cParams.I1 = parseFloat(cUi.i1Slider.value);
            cParams.V2 = parseFloat(cUi.v2Slider.value);
            cParams.R1 = parseFloat(cUi.r1Slider.value);
            cParams.R2 = parseFloat(cUi.r2Slider.value);
            cParams.R3 = parseFloat(cUi.r3Slider.value);

            cUi.i1Val.innerText = cParams.I1.toFixed(1) + " A";
            cUi.v2Val.innerText = cParams.V2 + " V";
            cUi.r1Val.innerText = cParams.R1 + " Ω";
            cUi.r2Val.innerText = cParams.R2 + " Ω";
            cUi.r3Val.innerText = cParams.R3 + " Ω";

            updateCircuitUI();
        }

        cUi.i1Slider.addEventListener('input', updateCircuitParams);
        cUi.v2Slider.addEventListener('input', updateCircuitParams);
        cUi.r1Slider.addEventListener('input', updateCircuitParams);
        cUi.r2Slider.addEventListener('input', updateCircuitParams);
        cUi.r3Slider.addEventListener('input', updateCircuitParams);

        cUi.btnToggleAnim.addEventListener('click', () => {
            animRunning = !animRunning;
            cUi.btnToggleAnim.innerText = animRunning ? "Pausar Flujo" : "Reanudar Flujo";
        });

        cUi.btnResetCircuit.addEventListener('click', () => {
            cUi.i1Slider.value = 2.0;
            cUi.v2Slider.value = 21;
            cUi.r1Slider.value = 12;
            cUi.r2Slider.value = 6;
            cUi.r3Slider.value = 5;
            updateCircuitParams();
        });

        function updateCircuitUI() {
            const res = solveCircuit();
            const dirI2 = res.I2 > 0.001 ? "↑ (Hacia arriba)" : (res.I2 < -0.001 ? "↓ (Invertida: hacia abajo)" : "(Nula)");
            const dirI3 = res.I3 > 0.001 ? "→ (Horario / Derecha)" : (res.I3 < -0.001 ? "← (Antihorario / Izquierda)" : "(Nula)");
            const polV1 = res.V1 >= 0 ? "(+ arriba / - abajo)" : "(Polaridad invertida: - arriba / + abajo)";

            cUi.mathDetails.innerHTML = `
                <b>1. Ley de Nodos (Nodo A):</b> I₁ + I₂ = I₃<br>
                <b>2. Malla Derecha:</b> -${cParams.R2}·I₂ + ${cParams.V2} - ${cParams.R3}·I₃ = 0<br>
                <b>3. Malla Izquierda:</b> V₁ - (${cParams.I1.toFixed(1)})(${cParams.R1}) + ${cParams.R2}·I₂ = 0<br>
                <hr style="border-color:#34495e; margin:8px 0;">
                <b>Corriente I₂:</b> <span class="force-highlight">${res.I2.toFixed(2)} A</span> <b>${dirI2}</b><br>
                <b>Corriente I₃:</b> <span class="force-highlight">${res.I3.toFixed(2)} A</span> <b>${dirI3}</b><br>
                <b>Fuente V₁:</b> <span class="warn-highlight">${res.V1.toFixed(2)} V</span> <b>${polV1}</b><br>
                <b>Balance Potencia:</b> <b>P_entregada = P_disipada = ${res.P_resistores.toFixed(1)} W</b>
            `;

            if (res.I2 < -0.001) {
                cUi.explanation.innerHTML = `Nota Física: Al ser V₂ menor que I₁·R₃ (${cParams.V2} V < ${(cParams.I1 * cParams.R3).toFixed(1)} V), parte de la corriente I₁ desciende por la rama central (I₂ < 0).`;
            } else if (Math.abs(res.I2) <= 0.001) {
                cUi.explanation.innerHTML = `Nota Física: Equilibrio en la rama central (I₂ = 0 A). Toda la corriente I₁ continúa directamente como I₃.`;
            } else {
                cUi.explanation.innerHTML = `Nota Física: La fuente V₂ impulsa corriente hacia arriba por R₂ (I₂ = ${res.I2.toFixed(2)} A), sumándose con I₁ en el nodo superior para formar I₃ = ${res.I3.toFixed(2)} A.`;
            }
        }

        // --- DIBUJO DEL CIRCUITO EN CANVAS ---
        function drawResistorV(ctx, x, yCenter, height, label) {
            const zigzags = 6;
            const step = height / zigzags;
            const amp = 11;
            ctx.strokeStyle = '#1f4e78';
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.moveTo(x, yCenter - height / 2);
            for (let i = 0; i < zigzags; i++) {
                const y1 = yCenter - height / 2 + i * step + step * 0.25;
                const y2 = yCenter - height / 2 + i * step + step * 0.75;
                const y3 = yCenter - height / 2 + (i + 1) * step;
                ctx.lineTo(x - amp, y1);
                ctx.lineTo(x + amp, y2);
                ctx.lineTo(x, y3);
            }
            ctx.stroke();

            ctx.fillStyle = '#111';
            ctx.font = 'bold 15px Segoe UI, Arial';
            ctx.fillText(label, x + 18, yCenter + 5);
        }

        function drawResistorH(ctx, xCenter, y, width, label) {
            const zigzags = 6;
            const step = width / zigzags;
            const amp = 11;
            ctx.strokeStyle = '#1f4e78';
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.moveTo(xCenter - width / 2, y);
            for (let i = 0; i < zigzags; i++) {
                const x1 = xCenter - width / 2 + i * step + step * 0.25;
                const x2 = xCenter - width / 2 + i * step + step * 0.75;
                const x3 = xCenter - width / 2 + (i + 1) * step;
                ctx.lineTo(x1, y - amp);
                ctx.lineTo(x2, y + amp);
                ctx.lineTo(x3, y);
            }
            ctx.stroke();

            ctx.fillStyle = '#111';
            ctx.font = 'bold 15px Segoe UI, Arial';
            ctx.fillText(label, xCenter - 32, y - 18);
        }

        function drawBatteryV(ctx, x, yCenter, plusOnTop, label) {
            // Dos celdas en serie como en el esquema original
            const offsets = [-14, -5, 5, 14];
            ctx.strokeStyle = '#000';
            offsets.forEach((dy, idx) => {
                const isLong = plusOnTop ? (idx % 2 === 0) : (idx % 2 === 1);
                ctx.lineWidth = isLong ? 2.5 : 4.5;
                const halfW = isLong ? 18 : 10;
                ctx.beginPath();
                ctx.moveTo(x - halfW, yCenter + dy);
                ctx.lineTo(x + halfW, yCenter + dy);
                ctx.stroke();
            });

            ctx.fillStyle = '#000';
            ctx.font = 'bold 16px Arial';
            if (plusOnTop) {
                ctx.fillText('+', x - 28, yCenter - 12);
                ctx.fillText('−', x - 28, yCenter + 22);
            } else {
                ctx.fillText('−', x - 28, yCenter - 12);
                ctx.fillText('+', x - 28, yCenter + 22);
            }

            ctx.font = 'bold 15px Segoe UI, Arial';
            ctx.fillText(label, x + 24, yCenter + 5);
        }

        function drawCurrentArrow(ctx, x1, y1, x2, y2, text, textPos) {
            ctx.strokeStyle = '#c0392b';
            ctx.fillStyle = '#c0392b';
            ctx.lineWidth = 2.5;
            const head = 9;
            const angle = Math.atan2(y2 - y1, x2 - x1);
            ctx.beginPath();
            ctx.moveTo(x1, y1);
            ctx.lineTo(x2, y2);
            ctx.lineTo(x2 - head * Math.cos(angle - Math.PI / 6), y2 - head * Math.sin(angle - Math.PI / 6));
            ctx.moveTo(x2, y2);
            ctx.lineTo(x2 - head * Math.cos(angle + Math.PI / 6), y2 - head * Math.sin(angle + Math.PI / 6));
            ctx.stroke();

            ctx.fillStyle = '#111';
            ctx.font = 'bold 15px Segoe UI, Arial';
            ctx.fillText(text, textPos.x, textPos.y);
        }

        function drawMovingDots(ctx, points, current, phase) {
            if (Math.abs(current) < 0.02) return;
            // Calcular longitud total de polilínea
            let segs = [];
            let totalLen = 0;
            for (let i = 0; i < points.length - 1; i++) {
                const dx = points[i + 1].x - points[i].x;
                const dy = points[i + 1].y - points[i].y;
                const len = Math.hypot(dx, dy);
                segs.push({ p1: points[i], p2: points[i + 1], len });
                totalLen += len;
            }

            const spacing = 45;
            const dir = current >= 0 ? 1 : -1;
            const offset = ((phase * dir * Math.min(Math.abs(current), 5) * 28) % spacing + spacing) % spacing;

            ctx.fillStyle = current >= 0 ? '#e67e22' : '#8e44ad';
            for (let d = offset; d < totalLen; d += spacing) {
                let acc = 0;
                for (let s of segs) {
                    if (d <= acc + s.len) {
                        const t = (d - acc) / s.len;
                        const px = s.p1.x + (s.p2.x - s.p1.x) * t;
                        const py = s.p1.y + (s.p2.y - s.p1.y) * t;
                        ctx.beginPath();
                        ctx.arc(px, py, 4.2, 0, Math.PI * 2);
                        ctx.fill();
                        break;
                    }
                    acc += s.len;
                }
            }
        }

        function drawCircuit(time) {
            if (!lastCTime) lastCTime = time;
            const dt = (time - lastCTime) / 1000;
            lastCTime = time;

            if (animRunning) {
                animPhase += dt;
            }

            const res = solveCircuit();
            cCtx.clearRect(0, 0, cCanvas.width, cCanvas.height);

            // Coordenadas principales
            const xL = 130;
            const xM = 390;
            const xR = 650;
            const yT = 70;
            const yB = 365;

            // Cables base
            cCtx.strokeStyle = '#111';
            cCtx.lineWidth = 3;

            // Rama izquierda (segmentos alrededor de R1 y V1)
            cCtx.beginPath();
            cCtx.moveTo(xM, yB);
            cCtx.lineTo(xL, yB);
            cCtx.lineTo(xL, 315); // abajo V1
            cCtx.moveTo(xL, 285); // arriba V1
            cCtx.lineTo(xL, 210); // abajo R1
            cCtx.moveTo(xL, 140); // arriba R1
            cCtx.lineTo(xL, yT);
            cCtx.lineTo(xM, yT);
            cCtx.stroke();

            // Rama central (segmentos alrededor de R2)
            cCtx.beginPath();
            cCtx.moveTo(xM, yB);
            cCtx.lineTo(xM, 260);
            cCtx.moveTo(xM, 190);
            cCtx.lineTo(xM, yT);
            cCtx.stroke();

            // Rama derecha (segmentos alrededor de V2 y R3)
            cCtx.beginPath();
            cCtx.moveTo(xM, yT);
            cCtx.lineTo(xR, yT);
            cCtx.lineTo(xR, 215); // arriba V2
            cCtx.moveTo(xR, 245); // abajo V2
            cCtx.lineTo(xR, yB);
            cCtx.lineTo(575, yB); // derecha R3
            cCtx.moveTo(505, yB); // izquierda R3
            cCtx.lineTo(xM, yB);
            cCtx.stroke();

            // Puntos de nodos A y B
            cCtx.fillStyle = '#1a5276';
            [yT, yB].forEach((ny, idx) => {
                cCtx.beginPath();
                cCtx.arc(xM, ny, 5.5, 0, Math.PI * 2);
                cCtx.fill();
                cCtx.font = 'bold 13px Segoe UI';
                cCtx.fillText(idx === 0 ? 'Nodo A' : 'Nodo B', xM - 22, idx === 0 ? ny - 12 : ny + 22);
            });

            // Cargas animadas por rama
            drawMovingDots(cCtx, [
                { x: xM, y: yB }, { x: xL, y: yB }, { x: xL, y: yT }, { x: xM, y: yT }
            ], cParams.I1, animPhase);

            drawMovingDots(cCtx, [
                { x: xM, y: yB }, { x: xM, y: yT }
            ], res.I2, animPhase);

            drawMovingDots(cCtx, [
                { x: xM, y: yT }, { x: xR, y: yT }, { x: xR, y: yB }, { x: xM, y: yB }
            ], res.I3, animPhase);

            // Componentes
            drawResistorV(cCtx, xL, 175, 70, `R₁ = ${cParams.R1} Ω`);
            drawBatteryV(cCtx, xL, 300, true, `V₁ = ${res.V1.toFixed(1)} V`);

            drawResistorV(cCtx, xM, 225, 70, `R₂ = ${cParams.R2} Ω`);

            drawBatteryV(cCtx, xR, 230, false, `V₂ = ${cParams.V2} V`);
            drawResistorH(cCtx, 540, yB, 70, `R₃ = ${cParams.R3} Ω`);

            // Flechas de corriente
            drawCurrentArrow(cCtx, 220, yT - 15, 290, yT - 15, `I₁ = ${cParams.I1.toFixed(1)} A`, { x: 215, y: yT - 25 });

            if (res.I2 >= 0) {
                drawCurrentArrow(cCtx, xM + 16, 155, xM + 16, 95, `I₂ = ${res.I2.toFixed(2)} A`, { x: xM + 26, y: 130 });
            } else {
                drawCurrentArrow(cCtx, xM + 16, 95, xM + 16, 155, `I₂ = ${res.I2.toFixed(2)} A`, { x: xM + 26, y: 130 });
            }

            if (res.I3 >= 0) {
                drawCurrentArrow(cCtx, 485, yT - 15, 555, yT - 15, `I₃ = ${res.I3.toFixed(2)} A`, { x: 485, y: yT - 25 });
            } else {
                drawCurrentArrow(cCtx, 555, yT - 15, 485, yT - 15, `I₃ = ${res.I3.toFixed(2)} A`, { x: 485, y: yT - 25 });
            }

            requestAnimationFrame(drawCircuit);
        }

        // --- INIT ---
        renderCStep();
        updateCircuitParams();
        requestAnimationFrame(drawCircuit);
    </script>
</body>
</html>
"""

    components.html(
        html_circuitos,
        height=1150,
        scrolling=True
    )
