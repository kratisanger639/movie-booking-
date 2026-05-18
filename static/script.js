
let selectedMovieId = null;

function selectMovie(id, title) {
    selectedMovieId = id;

    document.getElementById("selectedMovie").innerText =
        "Selected: " + title;

    document.getElementById("proceedBar").style.display = "flex";
}

function goToSeats() {
    if (selectedMovieId) {
        window.location.href = "/seats/" + selectedMovieId;
    } else {
        alert("Please select a movie first!");
    }
}
