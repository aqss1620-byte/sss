document.addEventListener('DOMContentLoaded', function () {
    const rainbowPerson = document.querySelector('.rainbow-avatar');
    let speed = 10;

    // "Please don't tap the developer"
    if (rainbowPerson) {
        rainbowPerson.addEventListener('click', function () {
            speed = Math.max(0.5, speed / 2);
            document.documentElement.style.setProperty('--disco-speed', speed + 's');
            alert("Please don't tap the developer.");
        });
    }

    // Idle Check
    let idleTime = 0;
    setInterval(function () {
        idleTime++
        if (idleTime > 5) { // 5 seconds mostly for testing, usually 60
            // console.log("Still watching?"); 
            // Maybe show a toast or change title
            document.title = "🌟 Checking the Vibe... 🐳";
        }
    }, 1000);

    // Reset idle on interaction
    document.onmousemove = document.onkeypress = function () {
        idleTime = 0;
        document.title = "SUPERSTAR PORTFOLIO";
    };

    // Whale Scroll Reaction - Optimized
    const whale = document.querySelector('.whale-reaction');
    let ticking = false;

    window.addEventListener('scroll', function () {
        if (!ticking) {
            window.requestAnimationFrame(function () {
                if (whale) {
                    if (window.scrollY % 500 < 50) { // Every 500px roughly
                        whale.classList.add('active');
                        setTimeout(() => whale.classList.remove('active'), 2000);
                    }
                }
                ticking = false;
            });
            ticking = true;
        }
    });

    // Footer Color Count Randomizer
    const colorCount = document.getElementById('color-count');
    if (colorCount) {
        setInterval(() => {
            colorCount.innerText = Math.floor(Math.random() * 10000) + " (approx)";
        }, 2000);
    }
});
