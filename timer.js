let timeLeft = 120;
let timer = document.getElementById("timer");

let countdown = setInterval(() => {
    timeLeft--;
    timer.textContent = "Time Left: " + timeLeft + " seconds";

    if (timeLeft <= 0) {
        clearInterval(countdown);
        document.getElementById("quizForm").submit();
    }
}, 1000);
