const fileUpload =
document.getElementById("fileUpload");

if (fileUpload) {

    fileUpload.addEventListener(
        "change",
        function () {

            const labelText =
            document.querySelector(
                ".file-picker span"
            );

            if (
                labelText &&
                this.files.length > 0
            ) {

                labelText.textContent =
                this.files[0].name;

            }

        }
    );

}


// ==========================
// CAMERA ELEMENTS
// ==========================

const video =
document.getElementById("video");

const startCamera =
document.getElementById("startCamera");

const stopCamera =
document.getElementById("stopCamera");

const emotionResult =
document.getElementById(
    "emotionResult"
);

const placeholder =
document.getElementById(
    "cameraPlaceholder"
);

let stream = null;

let interval = null;

let cameraRunning = false;


// ==========================
// START CAMERA
// ==========================

if (startCamera) {

    startCamera.addEventListener(
        "click",
        async () => {

            try {

                stream =
                await navigator
                .mediaDevices
                .getUserMedia({
                    video: true
                });

                cameraRunning = true;

                video.srcObject =
                stream;

                video.style.display =
                "block";

                if (placeholder) {

                    placeholder.style.display =
                    "none";

                }

                emotionResult.innerHTML =
                "Detecting...";

                interval =
                setInterval(
                    sendFrame,
                    1000
                );

            }

            catch (error) {

                console.error(
                    "Camera Error:",
                    error
                );

                emotionResult.innerHTML =
                "Camera access denied";

            }

        }
    );

}


// ==========================
// STOP CAMERA
// ==========================

if (stopCamera) {

    stopCamera.addEventListener(
        "click",
        () => {

            cameraRunning = false;

            if (stream) {

                stream
                .getTracks()
                .forEach(
                    track =>
                    track.stop()
                );

                stream = null;

            }

            if (interval) {

                clearInterval(
                    interval
                );

                interval = null;

            }

            video.srcObject =
            null;

            video.style.display =
            "none";

            if (placeholder) {

                placeholder.style.display =
                "flex";

            }

            emotionResult.innerHTML =
            "";

        }
    );

}


// ==========================
// SEND FRAME
// ==========================

async function sendFrame() {

    if (
        !cameraRunning ||
        !video ||
        !video.videoWidth
    ) {
        return;
    }

    const canvas =
    document.createElement(
        "canvas"
    );

    canvas.width =
    video.videoWidth;

    canvas.height =
    video.videoHeight;

    const ctx =
    canvas.getContext(
        "2d"
    );

    ctx.drawImage(
        video,
        0,
        0,
        canvas.width,
        canvas.height
    );

    const image =
    canvas.toDataURL(
        "image/jpeg"
    );

    try {

        const response =
        await fetch(
            "/predict_frame",
            {

                method: "POST",

                headers: {

                    "Content-Type":
                    "application/json"

                },

                body:
                JSON.stringify({

                    image: image

                })

            }
        );

        if (!cameraRunning) {
            return;
        }

        const result =
        await response.json();

        if (!cameraRunning) {
            return;
        }

        emotionResult.innerHTML =
        `${result.emotion}
        (${result.confidence}%)`;

    }

    catch (error) {

        console.error(
            "Prediction Error:",
            error
        );

    }

}