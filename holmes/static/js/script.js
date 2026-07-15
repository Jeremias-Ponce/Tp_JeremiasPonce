// Esperamos a que cargue todo el HTML de la pagina antes de ejecutar el script
document.addEventListener("DOMContentLoaded", () => {
    
    // Buscamos y guardamos todos los elementos que tengan la clase "btn-pista"
    const botones = document.querySelectorAll(".btn-pista");
    
    // Recorremos uno por uno todos los botones que encontramos
    botones.forEach(boton => {
        
        // Le decimos a cada boton que preste atencion a cuando le hagamos click
        boton.addEventListener("click", () => {
            
            // Hacemos que salte el cartelito emergente con el mensaje
            alert("¡Elemental, mi querido Watson! Has encontrado una nueva pista.");
        });
    });
});