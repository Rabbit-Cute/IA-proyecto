const lineas = [
    { id: "L1", nombre: "Línea 1", estaciones: [
        ["Talleres", "Talleres"], ["SanBernabe", "San Bernabé"],
        ["UnidadModelo", "Unidad Modelo"], ["Aztlan", "Aztlán"],
        ["Penitenciaria", "Penitenciaría"], ["AlfonsoReyes", "Alfonso Reyes"],
        ["Mitras", "Mitras"], ["SimonBolivar", "Simón Bolívar"],
        ["Hospital", "Hospital"], ["Edison", "Edison"],
        ["Central", "Central"], ["Cuauhtemoc", "Cuauhtémoc"],
        ["DelGolfo", "Del Golfo"], ["FelixUGomez", "Félix U. Gómez"],
        ["ParqueFundidora", "Parque Fundidora"], ["YGriega", "Y Griega"],
        ["EloyCavazos", "Eloy Cavazos"], ["LerdoDeTejada", "Lerdo de Tejada"],
        ["Exposicion", "Exposición"]
    ] },
    { id: "L2", nombre: "Línea 2", estaciones: [
        ["Sendero", "Sendero"], ["SantiagoTapia", "Santiago Tapia"],
        ["SanNicolas", "San Nicolás"], ["Anahuac", "Anáhuac"],
        ["Universidad", "Universidad"], ["NinosHeroes", "Niños Héroes"],
        ["Regina", "Regina"], ["GeneralAnaya", "Gral. Anaya"],
        ["Cuauhtemoc", "Cuauhtémoc"], ["Alameda", "Alameda"],
        ["Fundadores", "Fundadores"], ["PadreMier", "Padre Mier"],
        ["GeneralIZaragoza", "Gral. I. Zaragoza"]
    ] },
    { id: "L3", nombre: "Línea 3", estaciones: [
        ["GeneralIZaragoza", "Gral. I. Zaragoza"], ["SantaLucia", "Santa Lucía"],
        ["ColoniaObrera", "Col. Obrera"], ["FelixUGomez", "Félix U. Gómez"],
        ["Metalurgicos", "Metalúrgicos"], ["Moderna", "Col. Moderna"],
        ["RuizCortines", "Ruiz Cortines"], ["LosAngeles", "Los Ángeles"],
        ["HospitalMetropolitano", "Hospital Metropolitano"]
    ] }
];

const nombres = {};

for (let linea of lineas) {
    for (let estacion of linea.estaciones) {
        nombres[estacion[0]] = estacion[1];
    }
}

const puntos = {
    Talleres:[297,193], SanBernabe:[326,219], UnidadModelo:[355,241],
    Aztlan:[382,262], Penitenciaria:[433,293], AlfonsoReyes:[433,322],
    Mitras:[433,355], SimonBolivar:[433,391], Hospital:[432,429],
    Edison:[463,429], Central:[503,429], Cuauhtemoc:[538,438],
    DelGolfo:[584,453], FelixUGomez:[633,460], ParqueFundidora:[680,480],
    YGriega:[724,491], EloyCavazos:[773,503], LerdoDeTejada:[810,503],
    Exposicion:[849,503], Sendero:[630,123], SantiagoTapia:[629,155],
    SanNicolas:[615,190], Anahuac:[598,240], Universidad:[582,278],
    NinosHeroes:[566,314], Regina:[556,355], GeneralAnaya:[547,391],
    Alameda:[537,481], Fundadores:[534,513], PadreMier:[545,548],
    GeneralIZaragoza:[574,545], SantaLucia:[607,523],
    ColoniaObrera:[617,497], Metalurgicos:[639,424], Moderna:[649,387],
    RuizCortines:[683,366], LosAngeles:[713,343], HospitalMetropolitano:[739,323]
};

const selectOrigen = document.getElementById("origen");
const selectDestino = document.getElementById("destino");
const boton = document.getElementById("calcular");
const resultado = document.getElementById("resultado");
const campoSalida = document.getElementById("tiempo");
const btnAhora = document.getElementById("hora");


function normalizar(texto) {
    return texto.toLowerCase().normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .replace(/[^a-z0-9]/g, "");
}

function limpiarResultado() {
    resultado.classList.remove("visible");
    document.getElementById("capaRuta").innerHTML = "";
}

function cerrarLista(caja) {
    caja.querySelector(".listaEstaciones").hidden = true;
}

function mostrarLista(caja, texto) {
    const lista = caja.querySelector(".listaEstaciones");
    lista.innerHTML = "";
    let encontrados = 0;

    for (let linea of lineas) {
        let tituloCreado = false;
        for (let estacion of linea.estaciones) {
            let id = estacion[0];
            let nombre = estacion[1];
            if (!normalizar(nombre).startsWith(normalizar(texto))) continue;
            if (!tituloCreado) {
                let titulo = document.createElement("div");
                titulo.className = "nombreLinea " + linea.id;
                titulo.textContent = linea.nombre;
                lista.appendChild(titulo);
                tituloCreado = true;
            }
            let opcion = document.createElement("button");
            opcion.type = "button";
            opcion.className = "opcionEstacion";
            opcion.textContent = nombre;

            opcion.addEventListener("click", () => {
                caja.querySelector(".buscarEstacion").value = nombre;
                document.getElementById(caja.dataset.campo).value = id;
                cerrarLista(caja);
                limpiarResultado();
            });
            lista.appendChild(opcion);
            encontrados++;
        }
    }

    if (encontrados === 0) {
        let aviso = document.createElement("div");
        aviso.className = "sinResultados";
        aviso.textContent = "No se encontraron estaciones";
        lista.appendChild(aviso);
    }
    lista.hidden = false;
}

const buscadores = document.querySelectorAll(".combobox");

for (let caja of buscadores) {
    let texto = caja.querySelector(".buscarEstacion");
    let lista = caja.querySelector(".listaEstaciones");
    let botonLista = caja.querySelector(".abrirLista");

    texto.addEventListener("input", () => {
        document.getElementById(caja.dataset.campo).value = "";
        limpiarResultado();
        mostrarLista(caja, texto.value);
    });
    texto.addEventListener("focus", () => mostrarLista(caja, texto.value));

    botonLista.addEventListener("click", () => {
        if (lista.hidden) mostrarLista(caja, "");
        else cerrarLista(caja);
    });

    texto.addEventListener("keydown", (evento) => {
        if (evento.key === "Escape") cerrarLista(caja);
        if (evento.key === "Enter") {
            let opciones = lista.querySelectorAll(".opcionEstacion");
            if (opciones.length === 1) opciones[0].click();
            evento.preventDefault();
        }
    });
}

document.addEventListener("click", (evento) => {
    for (let caja of buscadores) {
        if (!caja.contains(evento.target)) cerrarLista(caja);
    }
});

function valorAhora() {
    const d = new Date();
    const dos = n => String(n).padStart(2, "0");

    return `${d.getFullYear()}-${dos(d.getMonth()+1)}-${dos(d.getDate())}` +
           `T${dos(d.getHours())}:${dos(d.getMinutes())}`;
}

campoSalida.value = valorAhora();

btnAhora.addEventListener("click", () => {
    campoSalida.value = valorAhora();
    limpiarResultado();
});

campoSalida.addEventListener("change", limpiarResultado);

function horaDeLlegada(salida, minutos) {
    const fecha = new Date(salida);
    fecha.setMinutes(fecha.getMinutes() + Math.round(minutos));

    return fecha.toLocaleString("es-ES", {
        dateStyle: "short",
        timeStyle: "short"
    });
}

async function pedirRuta(origen, destino) {
    const url = location.port === "8000"
        ? "/ruta"
        : "http://127.0.0.1:8000/ruta";

    const res = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ inicio: origen, fin: destino })
    });

    if (!res.ok) throw new Error("Error HTTP " + res.status);

    return await res.json();
}

function obtenerTramos(datos) {
    if (datos.result) return datos.result;

    const camino = datos.camino_detallado;
    if (!camino) return [];

    const tramos = [];
    let origen = camino[0].split("_")[0];
    let linea = camino[0].split("_")[1];

    for (let i = 1; i < camino.length; i++) {
        const estacion = camino[i].split("_")[0];
        const nuevaLinea = camino[i].split("_")[1];

        if (nuevaLinea !== linea) {
            tramos.push({
                origen: origen,
                destino: estacion,
                transbordo: estacion,
                linea: linea
            });
            origen = estacion;
            linea = nuevaLinea;
        }
    }
    tramos.push({
        origen: origen,
        destino: camino[camino.length-1].split("_")[0],
        transbordo: null,
        linea: linea
    });
    return tramos;
}

function mostrarRecorrido(datos, tramos) {
    const contenedor = document.getElementById("res-camino");
    contenedor.innerHTML = "";
    let posicion = 0;

    for (let tramo of tramos) {
        let titulo = document.createElement("p");
        titulo.className = "resumenLinea " + tramo.linea;
        titulo.textContent = "Línea " + tramo.linea.slice(1) + " · " +
            (nombres[tramo.origen] || tramo.origen) + " → " +
            (nombres[tramo.destino] || tramo.destino);
        contenedor.appendChild(titulo);

        let final = datos.camino.indexOf(tramo.destino, posicion);
        let estaciones = datos.camino.slice(posicion, final + 1);
        posicion = final + 1;

        let detalle = document.createElement("details");
        detalle.className = "detalleEstaciones " + tramo.linea;

        let abrir = document.createElement("summary");
        abrir.textContent = "Ver estaciones intermedias";
        detalle.appendChild(abrir);

        let lista = document.createElement("p");

        for (let i = 0; i < estaciones.length; i++) {
            if (i > 0) {
                lista.appendChild(document.createTextNode(" → "));
            }
            let nombre = document.createElement("span");
            nombre.className = "estacionDetalle " + tramo.linea;
            nombre.textContent = nombres[estaciones[i]] || estaciones[i];
            lista.appendChild(nombre);
        }
        detalle.appendChild(lista);
        contenedor.appendChild(detalle);

        if (tramo.transbordo !== null) {
            let aviso = document.createElement("p");
            aviso.className = "avisoTransbordo";

            aviso.textContent = "↪ Transbordo en " +
                (nombres[tramo.transbordo] || tramo.transbordo);

            contenedor.appendChild(aviso);
        }
    }
}

function crearSVG(tipo, atributos) {
    const elemento = document.createElementNS(
        "http://www.w3.org/2000/svg",
        tipo
    );
    for (let clave in atributos) {
        elemento.setAttribute(clave, atributos[clave]);
    }
    return elemento;
}

function dibujarRuta(camino, tramos) {
    const svg = document.getElementById("capaRuta");
    svg.innerHTML = "";
    let segmentos = [];

    for (let i = 1; i < camino.length; i++) {
        let a = puntos[camino[i-1]];
        let b = puntos[camino[i]];
        if (a && b && camino[i-1] !== camino[i]) {
            segmentos.push([a, b]);
        }
    }

    for (let borde = 0; borde < 2; borde++) {
        for (let segmento of segmentos) {
            svg.appendChild(crearSVG("line", {
                x1: segmento[0][0],
                y1: segmento[0][1],
                x2: segmento[1][0],
                y2: segmento[1][1],
                stroke: borde === 0 ? "white" : "#005BFF",
                "stroke-width": borde === 0 ? 15 : 9,
                "stroke-linecap": "round"
            }));
        }
    }

    function marcar(estacion, color) {
        let p = puntos[estacion];
        if (!p) return;

        svg.appendChild(crearSVG("circle", {
            cx: p[0],
            cy: p[1],
            r: 12,
            fill: color,
            stroke: "white",
            "stroke-width": 4
        }));
    }

    for (let estacion of camino) {
        let p = puntos[estacion];

        if (p) {
            svg.appendChild(crearSVG("circle", {
                cx: p[0],
                cy: p[1],
                r: 5,
                fill: "white",
                stroke: "#005BFF",
                "stroke-width": 3
            }));
        }
    }

    for (let tramo of tramos) {
        if (tramo.transbordo !== null) {
            marcar(tramo.transbordo, "#7A35F2");
        }
    }

    marcar(camino[0], "#00B4A1");
    marcar(camino[camino.length-1], "#E50083");
}

boton.addEventListener("click", async () => {
    if (!selectOrigen.value || !selectDestino.value) {
        alert("Origen y destino sin elegir");
        return;
    }
    if (selectOrigen.value === selectDestino.value) {
        alert("Origen y destino iguales");
        return;
    }
    limpiarResultado();
    boton.disabled = true;
    boton.textContent = "Calculando...";
    try {
        const datos = await pedirRuta(
            selectOrigen.value,
            selectDestino.value
        );
        const tramos = obtenerTramos(datos);

        if (!datos.camino || !datos.camino.length || !tramos.length) {
            throw new Error("No se ha recibido la ruta");
        }
        let transbordos = 0;

        for (let tramo of tramos) {
            if (tramo.transbordo !== null) transbordos++;
        }

        let minutos = datos.tiempo_total;

        if (minutos === undefined) {
            minutos = datos.costo_total - 5 * transbordos;
        }

        document.getElementById("res-coste").textContent = minutos;
        document.getElementById("res-transbordos").textContent = transbordos;
        document.getElementById("res-llegada").textContent = horaDeLlegada(campoSalida.value, minutos);

        mostrarRecorrido(datos, tramos);
        dibujarRuta(datos.camino, tramos);
        resultado.classList.add("visible");
    } catch (error) {
        alert("No se pudo calcular la ruta. " + error.message);
    } finally {
        boton.disabled = false;
        boton.textContent = "Calcular Ruta";
    }
});

const mapaVentana = document.getElementById("mapaVentana");
const mapaVisual = document.getElementById("mapaVisual");
const nivelZoom = document.getElementById("nivelZoom");

let zoomMapa = 100;

function cambiarZoom(nuevoZoom) {
    if (nuevoZoom < 75 || nuevoZoom > 200) return;
    let centroX = mapaVentana.scrollLeft + mapaVentana.clientWidth / 2;
    let centroY = mapaVentana.scrollTop + mapaVentana.clientHeight / 2;
    let cambio = nuevoZoom / zoomMapa;

    zoomMapa = nuevoZoom;

    mapaVisual.style.width = zoomMapa + "%";
    mapaVisual.style.margin = zoomMapa < 100 ? "0 auto" : "0";

    nivelZoom.textContent = zoomMapa + " %";

    mapaVentana.classList.toggle("ampliado", zoomMapa > 100);

    mapaVentana.scrollLeft =
        centroX * cambio - mapaVentana.clientWidth / 2;

    mapaVentana.scrollTop =
        centroY * cambio - mapaVentana.clientHeight / 2;
}

document.getElementById("acercarMapa").addEventListener("click", () => {
    cambiarZoom(zoomMapa + 25);
});

document.getElementById("alejarMapa").addEventListener("click", () => {
    cambiarZoom(zoomMapa - 25);
});

document.getElementById("reiniciarMapa").addEventListener("click", () => {
    cambiarZoom(100);
});

let arrastrando = false;
let xAnterior = 0;
let yAnterior = 0;

mapaVentana.addEventListener("pointerdown", (evento) => {
    if (zoomMapa <= 100) return;

    arrastrando = true;
    xAnterior = evento.clientX;
    yAnterior = evento.clientY;

    mapaVentana.classList.add("arrastrando");
    mapaVentana.setPointerCapture(evento.pointerId);
});

mapaVentana.addEventListener("pointermove", (evento) => {
    if (!arrastrando) return;

    mapaVentana.scrollLeft -= evento.clientX - xAnterior;
    mapaVentana.scrollTop -= evento.clientY - yAnterior;

    xAnterior = evento.clientX;
    yAnterior = evento.clientY;
});

for (let tipo of ["pointerup", "pointercancel"]) {
    mapaVentana.addEventListener(tipo, () => {
        arrastrando = false;
        mapaVentana.classList.remove("arrastrando");
    });
}
