
const selectOrigen = document.getElementById("origen");
const selectDestino = document.getElementById("destino");
const boton = document.getElementById("calcular");

boton.addEventListener("click", () => {
    if (!selectOrigen.value || !selectDestino.value) {
        alert("Origen y Destino sin elegir");
        return;
    } if (selectOrigen.value === selectDestino.value) {
        alert("Origen y Destino iguales");
        return;
    }
    console.log(`${selectOrigen.value} -> ${selectDestino.value}`);

    document.getElementById("resultado").classList.remove("visible");


});

async function pedirRuta(origen, destino) {
    const res = await fetch("http://127.0.0.1:8000/ruta", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ inicio: origen, fin: destino })
    });

    if (!res.ok) {
        throw new Error("HTTP " + res.status);
    }

    return await res.json();
}
boton.addEventListener("click", async () => {
    const datos = await pedirRuta(selectOrigen.value, selectDestino.value);
    console.log(datos);

    document.getElementById("res-coste").textContent = datos.costo_total;
    document.getElementById("resultado").classList.add("visible");

    let transbordos = 0;
    for (let i = 1; i < datos.camino.length; i++) {
        if (datos.camino[i] === datos.camino[i - 1]) transbordos++;
    }

    document.getElementById("res-transbordos").textContent = transbordos;

    document.getElementById("res-llegada").textContent =
        horaDeLlegada(campoSalida.value, datos.costo_total);

});


function valorAhora() {
    const d = new Date();
    const pad = (n) => String(n).padStart(2, "0");

    const anno = d.getFullYear();
    const mes = pad(d.getMonth() + 1);
    const dia = pad(d.getDate());
    const hora = pad(d.getHours());
    const min = pad(d.getMinutes());

    return `${anno}-${mes}-${dia}T${hora}:${min}`;
}

const campoSalida = document.getElementById("tiempo");
const btnAhora = document.getElementById("hora");

campoSalida.value = valorAhora();

btnAhora.addEventListener("click", () => {
    campoSalida.value = valorAhora();
});

function horaDeLlegada(salida, minutos) {
    if (!salida) return "-";

    const d = new Date(salida);
    d.setMinutes(d.getMinutes() + Math.round(minutos));

    const pad = (n) => String(n).padStart(2, "0");
    return `${pad(d.getHours())}:${pad(d.getMinutes())}`;
}