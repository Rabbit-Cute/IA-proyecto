let lineas = [];
const nombres = {};
const puntos = {};

async function cargarEstaciones() {
    const res = await fetch("http://127.0.0.1:8000/estaciones");
    const datos = await res.json();

    lineas = [
        { id: "L1", nombre: "Línea 1", estaciones: [] },
        { id: "L2", nombre: "Línea 2", estaciones: [] },
        { id: "L3", nombre: "Línea 3", estaciones: [] }
    ];

    for (let i = 0; i < datos.length; i++) {
        const estacion = datos[i];

        for (let j = 0; j < lineas.length; j++) {
            if (lineas[j].id === estacion.linea) {
                lineas[j].estaciones.push([estacion.id, estacion.nombre]);
            }
        }

        nombres[estacion.id] = estacion.nombre;
        if (estacion.x !== null) {
            puntos[estacion.id] = [estacion.x, estacion.y]; 
        }

    }
}

cargarEstaciones();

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
