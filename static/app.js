document.addEventListener("DOMContentLoaded", () => {

    const themeBtn =
    document.getElementById("themeBtn");

    themeBtn.addEventListener(
        "click",
        () => {

            document.body.classList.toggle(
                "light-mode"
            );

            if(
                document.body.classList.contains(
                    "light-mode"
                )
            ){

                themeBtn.innerHTML =
                "🌙 Dark Mode";

            }else{

                themeBtn.innerHTML =
                "☀️ Light Mode";
            }

        }
    );

    const voiceBtn =
    document.getElementById("voiceBtn");

    if(
        'webkitSpeechRecognition'
        in window
    ){

        const recognition =
        new webkitSpeechRecognition();

        recognition.continuous =
        false;

        recognition.interimResults =
        false;

        recognition.lang =
        "en-US";

        voiceBtn.addEventListener(
            "click",
            () => {

                recognition.start();

                voiceBtn.innerHTML =
                "🎙 Listening...";
            }
        );

        recognition.onresult =
        function(event){

            document.getElementById(
                "text"
            ).value =
            event.results[0][0].transcript;

            voiceBtn.innerHTML =
            "🎤 Voice Input";
        };

        recognition.onerror =
        function(){

            voiceBtn.innerHTML =
            "🎤 Voice Input";
        };

    }else{

        voiceBtn.style.display =
        "none";
    }


    const speakBtn =
document.getElementById(
"speakResultBtn"
);

if(speakBtn){

speakBtn.addEventListener(
"click",
()=>{

const emotion =
speakBtn.dataset.emotion;

const stress =
speakBtn.dataset.stress;

const motivation =
speakBtn.dataset.motivation;

const text = `
Emotion detected ${emotion}.
Stress level ${stress}.
${motivation}
`;

const speech =
new SpeechSynthesisUtterance(
text
);

speech.rate = 1;

window.speechSynthesis.speak(
speech
);

});
}









function testSpeak(){

    const speech =
    new SpeechSynthesisUtterance(
        "Hello Sakshi. Your AI assistant is working."
    );

    window.speechSynthesis.speak(
        speech
    );
}

});