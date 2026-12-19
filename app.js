const input = document.getElementById("yeu-cau");
const button = document.getElementById("dich-ra");
const meaning = document.getElementById("y-nghia");
const ScopeLevel = document.getElementById("muc-do");
const answer = document.getElementById("tra-loi");

button.addEventListener("click", function() {
    const url = "http://127.0.0.1:5000/dich?cau=" + encodeURIComponent(input.value);
    fetch(url)
    .then(function(respond) {
        return respond.json();
    })
    .then(function(data) {
        meaning.textContent = data.y_nghia;
        ScopeLevel.textContent = data.muc_do;
        answer.textContent = data.tra_loi;
    });
    console.log(input.value);
});