let mediaRecorder;
let audioChunks = [];

const startBtn = document.getElementById('startBtn');
const stopBtn = document.getElementById('stopBtn');

startBtn.addEventListener('click', () => {
    if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
        navigator.mediaDevices.getUserMedia({ audio: true })
            .then(stream => {
                mediaRecorder = new MediaRecorder(stream);
                audioChunks = [];

                mediaRecorder.addEventListener('dataavailable', event => {
                    audioChunks.push(event.data);
                });

                mediaRecorder.addEventListener('stop', () => {
                    const audioBlob = new Blob(audioChunks, { type: 'audio/ogg; codecs=opus' });

                    const audioUrl = URL.createObjectURL(audioBlob);

                    const audioElement = document.createElement('audio');
                    audioElement.controls = true;
                    audioElement.src = audioUrl;
                    document.body.appendChild(audioElement);

                    const formData = new FormData();
                    formData.append('audio', audioBlob, 'kayit.ogg');

                    fetch('/uploadAudio', {
                        method: 'POST',
                        body: formData
                    })
                        .then(response => response.text())
                        .then(result => console.log("Sunucu cevabı:", result))
                        .catch(error => console.error("Dosya yükleme hatası:", error));
                });


                mediaRecorder.start();
                startBtn.disabled = true;
                stopBtn.disabled = false;
                console.log("Kayıt başladı...");
            })
            .catch(error => {
                console.error("Mikrofona erişilemedi:", error);
            });
    } else {
        console.error("Tarayıcınız getUserMedia API'sini desteklemiyor.");
    }
});

stopBtn.addEventListener('click', () => {
    if (mediaRecorder && mediaRecorder.state !== 'inactive') {
        mediaRecorder.stop();
        startBtn.disabled = false;
        stopBtn.disabled = true;
        console.log("Kayıt durduruldu.");
    }
});
