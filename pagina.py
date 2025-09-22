import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Luis Alberto Spinetta", page_icon="🎸")

# Barra lateral de navegación
st.sidebar.title("Navegación")
pagina = st.sidebar.selectbox(
    "Ir a la página:",
    ["Inicio", "Biografía", "Almendra y Pescado Rabioso", "Invisible y Spinetta Jade", "Legado y Frases"]
)

# ----------- PÁGINA: INICIO -----------
if pagina == "Inicio":
    st.title("🎸 Luis Alberto Spinetta - Sitio Interactivo")
    st.image("https://www.elindependiente.com.ar/elindependiente/1.0/img/025635440.jpg", caption="Luis Alberto Spinetta")

    st.write("""
    Bienvenido a este espacio dedicado a uno de los músicos más trascendentales de Argentina y Latinoamérica:  
    **Luis Alberto Spinetta**, conocido también como "El Flaco", un verdadero poeta del rock nacional.

    Este sitio busca ser un homenaje a su inmensa trayectoria, su legado artístico y su influencia profunda en la música, la poesía y la cultura.  
    A lo largo de estas páginas, podrás adentrarte en su mundo, descubrir sus bandas, sus discos más emblemáticos y la filosofía que marcó su obra.  

    Desde sus inicios en la década de los 60 hasta su madurez creativa en los 80 y 90, Spinetta nos mostró que la música puede ser un vehículo para la expresión más pura del alma humana.

    Te invitamos a navegar, escuchar, leer y emocionarte con el legado del Flaco.
    """)

    st.video("https://www.youtube.com/watch?v=ug3qAccofYs")


# ----------- PÁGINA: BIOGRAFÍA -----------
elif pagina == "Biografía":
    st.title("🎤 Luis Alberto Spinetta - Biografía")
    st.image("https://media1.tenor.com/images/19d2fd2580f8ded366742fdc86c44462/tenor.gif?itemid=8641978")

    st.write("""
    Luis Alberto Spinetta nació el 23 de enero de 1950 en Buenos Aires. Desde muy joven mostró una inclinación hacia la música y la poesía,  
    que luego fusionaría de forma magistral para crear una obra única.

    Su adolescencia estuvo marcada por la influencia del rock psicodélico, el jazz y la literatura, elementos que moldearon su estilo.  
    Con solo 17 años formó la banda **Almendra**, que rápidamente se convirtió en un referente para toda una generación.

    A lo largo de su carrera, Spinetta no sólo revolucionó el rock argentino sino que también fue un adelantado en la experimentación musical,  
    apostando siempre a la originalidad y a la profundidad de sus mensajes.

    Más que un músico, fue un creador de universos poéticos y sonoros, un innovador que rompió con esquemas rígidos para explorar nuevas formas de expresión.
    """)

    st.markdown("### 🎶 Características de su música")
    st.markdown("""
    - **Letras poéticas y filosóficas:** sus textos exploran temas como el amor, la existencia, la espiritualidad y la crítica social.  
    - **Fusión de géneros:** mezcla de rock, jazz, tango, folklore y música experimental.  
    - **Influencia literaria:** inspirado por poetas como Borges, Rimbaud y Whitman, su obra es rica en metáforas y simbolismos.  
    - **Experimentación sonora:** constante búsqueda de nuevos sonidos, técnicas y arreglos que desafían lo convencional.  
    - **Sensibilidad artística:** su música refleja una profunda conexión con la naturaleza y la condición humana.
    """)


# ----------- PÁGINA: ALMENDRA Y PESCADO RABIOSO -----------
elif pagina == "Almendra y Pescado Rabioso":
    st.title("🎸 Almendra y Pescado Rabioso")

    st.header("🌰 Almendra (1967–1970)")
    st.image("https://th.bing.com/th/id/OIP.ogCxSUl-bLIqZgJS-CoEPwHaHa?o=7rm=3&rs=1&pid=ImgDetMain&o=7&rm=3", caption="Álbum Almendra (1969)")

    st.write("""
    Almendra fue la banda que marcó el inicio de la revolución del rock nacional en Argentina.  
    Su música fusionaba elementos del rock psicodélico con la sensibilidad del folk, creando un sonido fresco y auténtico.

    El disco homónimo *Almendra* (1969) es considerado una obra fundacional, con canciones que se han convertido en himnos generacionales.  
    La voz y guitarra de Spinetta, junto a las letras profundas y el talento de los demás integrantes, crearon un legado que sigue vigente.

    Canciones como *Muchacha (ojos de papel)*, considerada una de las baladas más hermosas del rock en español, y *Ana no duerme* reflejan la habilidad del Flaco para combinar emotividad y poesía.

    Almendra sentó las bases para el desarrollo del rock argentino como expresión cultural y social.
    """)

    # Audio local (debe estar en la misma carpeta del script)
    st.audio("color humano.mp3")

    st.divider()

    st.header("🐟 Pescado Rabioso (1971–1973)")
    st.image("https://tse3.mm.bing.net/th/id/OIP.xzx5zAA8gOy7glD8m54fpwHaGm?rs=1&pid=ImgDetMain&o=7&rm=3", caption="Artaud (1973)")

    st.write("""
    Tras la disolución de Almendra, Spinetta creó **Pescado Rabioso**, una banda con un sonido más crudo, eléctrico y psicodélico.  
    Fue un proyecto que exploró las fronteras del rock progresivo y el blues, con una energía intensa y letras cargadas de simbolismo.

    El disco *Artaud* (1973) es considerado una obra maestra, no solo dentro del rock argentino, sino a nivel internacional.  
    Inspirado en el poeta y dramaturgo Antonin Artaud, este álbum rompió esquemas musicales y estéticos,  
    y representa el punto máximo de la creatividad de Spinetta en esa época.

    Canciones como *Cantata de puentes amarillos* y *Todas las hojas son del viento* son ejemplos de su capacidad para crear atmósferas sonoras únicas.

    Pescado Rabioso consolidó la figura de Spinetta como un artista revolucionario e innovador.
    """)

    st.audio("bajan.mp3")


# ----------- PÁGINA: INVISIBLE Y SPINETTA JADE -----------
elif pagina == "Invisible y Spinetta Jade":
    st.title("🎷 Invisible y Spinetta Jade")

    st.header("👁️ Invisible (1974–1977)")
    st.image("https://tse2.mm.bing.net/th/id/OIP.UhTjzNE5TTrPyAKztuY8XAHaHa?rs=1&pid=ImgDetMain&o=7&rm=3", caption="Durazno Sangrando (1975)")

    st.write("""
    En los años 70, Spinetta fundó **Invisible**, un grupo que apostó al rock progresivo y sinfónico.  
    Este proyecto se caracterizó por composiciones elaboradas, armonías sofisticadas y letras con profundas reflexiones filosóficas y espirituales.

    Los discos *Invisible* (1974), *Durazno Sangrando* (1975) y *El Jardín de los Presentes* (1976) son considerados clásicos que muestran la evolución musical y conceptual del Flaco.

    La música de Invisible explora conceptos como la existencia, la dualidad y la conexión humana,  
    siempre con una propuesta sonora rica en texturas y experimentación instrumental.

    Este período representa la madurez artística y la búsqueda constante de Spinetta por trascender los límites del rock tradicional.
    """)

    st.audio("alarma entre los angeles.mp3")

    st.divider()

    st.header("🎹 Spinetta Jade (1980–1985)")
    st.image("https://i.scdn.co/image/ab67616d0000b2736d40a801824096903a2f460b", caption="Spinetta en los 80")

    st.write("""
    A principios de los 80, con la llegada de nuevas corrientes musicales, Spinetta formó **Spinetta Jade**,  
    un grupo que fusionó rock con jazz, funk y música electrónica, adelantándose a muchas tendencias de la época.

    En esta etapa se reflejan búsquedas armónicas complejas y letras metafísicas, que invitan a la introspección y la exploración del ser.

    Discos como *Alma de Diamante* (1980), *Bajo Belgrano* (1983) y *Madre en Años Luz* (1984) son ejemplos de esta etapa experimental y vanguardista.

    Spinetta Jade muestra el lado más ecléctico y versátil del artista, quien nunca dejó de reinventarse y desafiar sus propios límites creativos.
    """)

    st.audio("vas a illuminar la casa.mp3")  # Asegúrate de tener este archivo en tu carpeta


# ----------- PÁGINA: LEGADO Y FRASES -----------
elif pagina == "Legado y Frases":
    st.title("🌟 Legado de Spinetta")

    st.write("""
    Luis Alberto Spinetta es una figura central en la historia cultural argentina.  
    Su legado va mucho más allá de la música, ya que su pensamiento, su poesía y su compromiso con el arte como forma de vida  
    han inspirado a múltiples generaciones.

    Su obra invita a reflexionar sobre la condición humana, la espiritualidad, el amor y la búsqueda de sentido en el mundo contemporáneo.

    A través de su música, Spinetta nos enseñó que el arte puede ser un refugio, un espacio de resistencia y un camino hacia la transformación personal y colectiva.

    Aunque falleció el 8 de febrero de 2012, su influencia sigue viva en músicos, poetas y amantes del arte de todo el mundo.
    """)

    st.subheader("📜 Frases célebres")
    st.markdown("""
    > "Mañana es mejor."  

    > "El arte no sirve para nada, salvo para hacernos mejores."  

    > "Solo pretendo ser alguien que dice lo que siente y lo que piensa con su música."  

    > "El poder de la música está en su capacidad para transformar la realidad."  

    > "La poesía y la música son lenguajes que nos conectan con lo más profundo del ser humano."  

    > "La vida es un sueño, y la música es el lenguaje con el que lo soñamos."  
    """)

    st.divider()

    st.subheader("📺 Documental y homenajes")
    st.video("https://www.youtube.com/watch?v=IXwCK9JQ07Y")

    st.info("""
    En 2009, Spinetta reunió a todos sus proyectos musicales en un histórico show llamado *Las Bandas Eternas*.  
    Este evento fue una celebración de su legado artístico y un momento de unión entre las distintas etapas de su carrera.

    Además, se han realizado múltiples homenajes, conciertos tributo y producciones audiovisuales que mantienen viva la memoria de su obra.  

    Su música sigue siendo un faro para quienes buscan en el arte una forma de expresión sincera, profunda y transformadora.
    """)
