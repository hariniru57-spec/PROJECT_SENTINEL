
const timeline = document.getElementById("timeline");

let recoveryReady = false;


// UPDATE LIVE METRICS
async function updateMetrics() {
    try {
        const response = await fetch("/api/metrics");

        if (!response.ok) {
            throw new Error("Server error: " + response.status);
        }

        const data = await response.json();

        const cpu = Number(data.cpu);
        const ram = Number(data.ram);

        // CPU AND RAM
        document.getElementById("cpu").innerText = cpu.toFixed(1);
        document.getElementById("ram").innerText = ram.toFixed(1);

        document.getElementById("cpu-bar").style.width = cpu + "%";
        document.getElementById("ram-bar").style.width = ram + "%";


        // ADAPTIVE AI
        document.getElementById("ai-status").innerText = data.ai_status;
        document.getElementById("ai-message").innerText = data.ai_message;


        // INCIDENT DETECTION
        const incidents = [];

        if (cpu >= 85) {
            incidents.push("High CPU usage: " + cpu.toFixed(1) + "%");
        }

        if (ram >= 90) {
            incidents.push("High RAM usage: " + ram.toFixed(1) + "%");
        }

        if (data.ai_status === "Anomaly") {
            incidents.push("Adaptive AI detected unusual system behaviour");
        }

        const status = document.getElementById("status");

        if (incidents.length > 0) {

            document.getElementById("overall").innerText =
                "⚠ Resource Usage Alert";

            document.getElementById("message").innerText =
                "Anomaly detected in system resources.";

            document.getElementById("incident-list").innerText =
                incidents.join("\n");

            status.style.background = "#38291c";

        } else {

            document.getElementById("overall").innerText =
                "✓ All Systems Operational";

            document.getElementById("message").innerText =
                "Your machine is healthy.";

            document.getElementById("incident-list").innerText =
                "No active incidents.";

            status.style.background = "#12332f";
        }


        // ACTIVITY TIMELINE
        if (timeline) {
            timeline.innerText =
                "Last updated: " + new Date().toLocaleTimeString();
        }

    } catch (error) {

        const overall = document.getElementById("overall");
        const message = document.getElementById("message");

        if (overall) {
            overall.innerText = "Monitoring Server Offline";
        }

        if (message) {
            message.innerText = "Please check your Flask application.";
        }

        console.error("Metrics Error:", error);
    }
}



// GEMINI AI ANALYSIS
async function analyzeWithGemini() {

    const button = document.getElementById("analyze-btn");
    const result = document.getElementById("gemini-analysis");

    const recoveryStatus = document.getElementById("recovery-status");
    const recoveryMessage = document.getElementById("recovery-message");

    const approveBtn = document.getElementById("approve-btn");
    const rejectBtn = document.getElementById("reject-btn");

    if (!button || !result) {
        console.error("Gemini HTML elements not found");
        return;
    }

    button.disabled = true;
    button.innerText = "Analyzing...";

    recoveryReady = false;

    if (approveBtn) approveBtn.disabled = true;
    if (rejectBtn) rejectBtn.disabled = true;

    if (recoveryStatus) {
        recoveryStatus.innerText = "Waiting for AI analysis";
    }

    if (recoveryMessage) {
        recoveryMessage.innerText =
            "Gemini is analyzing system performance.";
    }

    result.innerText =
        "Gemini AI is analyzing system performance...";


    try {

        const response = await fetch("/api/analyze");

        if (!response.ok) {
            throw new Error("API request failed: " + response.status);
        }

        const data = await response.json();

        if (!data.gemini_analysis ||
            data.gemini_analysis.startsWith("Gemini analysis error:")) {

            throw new Error(
                data.gemini_analysis || "Analysis unavailable"
            );
        }


        // DISPLAY GEMINI RESULT
        result.innerText = data.gemini_analysis;


        // ENABLE HUMAN APPROVAL
        recoveryReady = true;

        if (recoveryStatus) {
            recoveryStatus.innerText = "Approval Required";
        }

        if (recoveryMessage) {
            recoveryMessage.innerText =
                "Review Gemini suggestions before approving demo recovery.";
        }

        if (approveBtn) approveBtn.disabled = false;
        if (rejectBtn) rejectBtn.disabled = false;

        if (timeline) {
            timeline.innerText =
                "Gemini analysis completed: " +
                new Date().toLocaleTimeString();
        }


    } catch (error) {

        result.innerText =
            "Unable to get Gemini analysis. Please try again.";

        if (recoveryStatus) {
            recoveryStatus.innerText = "Analysis Failed";
        }

        if (recoveryMessage) {
            recoveryMessage.innerText =
                "Recovery approval is unavailable until analysis succeeds.";
        }

        console.error("Gemini Error:", error);

    } finally {

        button.disabled = false;
        button.innerText = "Analyze with Gemini AI";
    }
}



// APPROVE SAFE DEMO RECOVERY
function approveRecovery() {

    if (!recoveryReady) {
        return;
    }

    const recoveryStatus = document.getElementById("recovery-status");
    const recoveryMessage = document.getElementById("recovery-message");

    const approveBtn = document.getElementById("approve-btn");
    const rejectBtn = document.getElementById("reject-btn");

    if (recoveryStatus) {
        recoveryStatus.innerText = "Demo Recovery Approved";
    }

    if (recoveryMessage) {
        recoveryMessage.innerText =
            "Approval recorded. This is a simulation only. No real system processes or services were changed.";
    }

    if (approveBtn) approveBtn.disabled = true;
    if (rejectBtn) rejectBtn.disabled = true;

    recoveryReady = false;

    if (timeline) {
        timeline.innerText =
            "Demo recovery approved: " +
            new Date().toLocaleTimeString();
    }
}



// REJECT RECOVERY
function rejectRecovery() {

    if (!recoveryReady) {
        return;
    }

    const recoveryStatus = document.getElementById("recovery-status");
    const recoveryMessage = document.getElementById("recovery-message");

    const approveBtn = document.getElementById("approve-btn");
    const rejectBtn = document.getElementById("reject-btn");

    if (recoveryStatus) {
        recoveryStatus.innerText = "Recovery Rejected";
    }

    if (recoveryMessage) {
        recoveryMessage.innerText =
            "User rejected the suggested recovery. No system changes were made.";
    }

    if (approveBtn) approveBtn.disabled = true;
    if (rejectBtn) rejectBtn.disabled = true;

    recoveryReady = false;

    if (timeline) {
        timeline.innerText =
            "Recovery rejected: " +
            new Date().toLocaleTimeString();
    }
}



// START MONITORING
updateMetrics();

setInterval(updateMetrics, 2000);
