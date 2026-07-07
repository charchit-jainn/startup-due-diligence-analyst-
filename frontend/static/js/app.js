/* ==========================================
   Upload Page
========================================== */

const browseBtn = document.getElementById("browseBtn");
const fileInput = document.getElementById("fileInput");
const selectedFile = document.getElementById("selectedFile");
const uploadForm = document.getElementById("uploadForm");
const uploadResult = document.getElementById("uploadResult");

if (browseBtn && fileInput) {

    browseBtn.addEventListener("click", () => {

        fileInput.click();

    });

}

if (fileInput && selectedFile) {

    fileInput.addEventListener("change", () => {

        if (fileInput.files.length > 0) {

            selectedFile.innerHTML =
                `<i class="fa-solid fa-file"></i>
                <strong>${fileInput.files[0].name}</strong>`;

        }

    });

}

if (uploadForm) {

    uploadForm.addEventListener("submit", async (event) => {

        event.preventDefault();

        if (fileInput.files.length === 0) {

            alert("Please choose a file.");

            return;

        }

        const submitButton =
            uploadForm.querySelector("button[type='submit']");

        submitButton.disabled = true;

        submitButton.innerText = "Uploading...";

        const formData = new FormData();

        formData.append(
            "file",
            fileInput.files[0]
        );

        try {

            const response = await fetch(
                "/api/v1/upload/",
                {
                    method: "POST",
                    body: formData,
                }
            );

            const data = await response.json();

            if (response.ok) {

                uploadResult.innerHTML = `
                    <div class="success-box">

                        <h4>✅ Upload Successful</h4>

                        <p>
                            ${data.message}
                        </p>

                    </div>
                `;

            }

            else {

                uploadResult.innerHTML = `
                    <div class="error-box">

                        <h4>Upload Failed</h4>

                        <p>${data.detail}</p>

                    </div>
                `;

            }

        }

        catch (error) {

            uploadResult.innerHTML = `
                <div class="error-box">

                    <h4>Server Error</h4>

                    <p>${error}</p>

                </div>
            `;

        }

        finally {

            submitButton.disabled = false;

            submitButton.innerText = "Upload Document";

        }

    });

}

/* ==========================================
   Chat Page
========================================== */

const chatForm = document.getElementById("chatForm");

const chatMessages =
    document.getElementById("chatMessages");

const userMessage =
    document.getElementById("userMessage");

if (chatForm) {

    chatForm.addEventListener("submit", async (event) => {

        event.preventDefault();

        const question = userMessage.value.trim();

        if (question === "") {

            return;

        }

        addUserMessage(question);

        userMessage.value = "";

        const typing = document.createElement("div");

        typing.className = "ai-message";

        typing.id = "typing";

        typing.innerHTML =
            "<strong>AI</strong><p>Typing...</p>";

        chatMessages.appendChild(typing);

        scrollChat();

        try {

            const response = await fetch(
                "/api/v1/chat/",
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json",
                    },

                    body: JSON.stringify({
                        question: question,
                    }),

                }
            );

            const data = await response.json();

            document
                .getElementById("typing")
                .remove();

            addAIMessage(data.answer);

        }

        catch (error) {

            document
                .getElementById("typing")
                .remove();

            addAIMessage(
                "❌ Unable to connect to the server."
            );

        }

    });

}

function addUserMessage(message) {

    const div =
        document.createElement("div");

    div.className = "user-message";

    div.innerHTML =
        `<strong>You</strong><p>${message}</p>`;

    chatMessages.appendChild(div);

    scrollChat();

}

function addAIMessage(message) {

    const div =
        document.createElement("div");

    div.className = "ai-message";

    div.innerHTML =
        `<strong>AI Assistant</strong><p>${message}</p>`;

    chatMessages.appendChild(div);

    scrollChat();

}

function scrollChat() {

    chatMessages.scrollTop =
        chatMessages.scrollHeight;

}
/* ==========================================
   Report Page
========================================== */

const generateReportBtn =
document.getElementById("generateReportBtn");

const reportContainer =
document.getElementById("reportContainer");

const loadingSpinner =
document.getElementById("loadingSpinner");

if(generateReportBtn){

generateReportBtn.addEventListener(

"click",

async()=>{

loadingSpinner.style.display="block";

reportContainer.innerHTML="";

try{

const response=await fetch(

"/api/v1/report/",

{

method:"POST"

}

);

const report=await response.json();

loadingSpinner.style.display="none";

displayReport(report.report);

}

catch(error){

loadingSpinner.style.display="none";

reportContainer.innerHTML=

`

<div class="alert alert-danger">

Unable to generate report.

</div>

`;

}

}

);

}
function displayReport(report) {

    reportContainer.innerHTML = "";

    // Confidence Score
    reportContainer.innerHTML += `
        <div class="confidence-box">

            <h2>Confidence Score</h2>

            <div class="confidence-score">

                ${report.confidence_score}%

            </div>

        </div>
    `;

    for (const [key, value] of Object.entries(report)) {

        if (key === "confidence_score") continue;

        // -----------------------
        // Risks
        // -----------------------

        if (key === "risks") {

            reportContainer.innerHTML += `

            <div class="report-card">

                <h3>Risks</h3>

                <ul>

                    ${value.map(r => `<li>${r}</li>`).join("")}

                </ul>

            </div>

            `;

            continue;

        }

        // -----------------------
        // SWOT
        // -----------------------

        if (key === "swot") {

            reportContainer.innerHTML += `

            <div class="report-card">

                <h3>SWOT Analysis</h3>

                <h5>Strengths</h5>

                <ul>
                    ${value.strengths.map(x => `<li>${x}</li>`).join("")}
                </ul>

                <h5>Weaknesses</h5>

                <ul>
                    ${value.weaknesses.map(x => `<li>${x}</li>`).join("")}
                </ul>

                <h5>Opportunities</h5>

                <ul>
                    ${value.opportunities.map(x => `<li>${x}</li>`).join("")}
                </ul>

                <h5>Threats</h5>

                <ul>
                    ${value.threats.map(x => `<li>${x}</li>`).join("")}
                </ul>

            </div>

            `;

            continue;

        }

        // -----------------------
        // Investment Score
        // -----------------------

        if (key === "investment_score") {

            reportContainer.innerHTML += `

            <div class="report-card">

                <h3>Investment Score</h3>

                <table class="table table-striped">

                    <tbody>

                        ${Object.entries(value).map(
                            ([k, v]) => `

                            <tr>

                                <td>${formatHeading(k)}</td>

                                <td><strong>${v}/10</strong></td>

                            </tr>

                        `
                        ).join("")}

                    </tbody>

                </table>

            </div>

            `;

            continue;

        }

        // -----------------------
        // Investment Recommendation
        // -----------------------

        if (key === "investment_recommendation") {

            reportContainer.innerHTML += `

            <div class="report-card">

                <h3>Investment Recommendation</h3>

                <p>

                    ${value || "No recommendation generated."}

                </p>

            </div>

            `;

            continue;

        }

        // -----------------------
        // Normal Text Fields
        // -----------------------

        reportContainer.innerHTML += `

        <div class="report-card">

            <h3>${formatHeading(key)}</h3>

            <p>${value}</p>

        </div>

        `;

    }

}

function formatHeading(text) {

    return text
        .replaceAll("_", " ")
        .replace(/\b\w/g, c => c.toUpperCase());

}
