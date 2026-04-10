const chat = document.getElementById("chat");

let step = 0;
let booking = {};

function addMessage(text, type){
    const div = document.createElement("div");
    div.className = "msg " + type;
    div.innerText = text;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

function handleKey(e){
    if(e.key === "Enter") sendMessage();
}

function showTyping(){
    const div = document.createElement("div");
    div.className = "msg bot typing";
    div.id = "typing";
    div.innerHTML = '<div class="dot"></div><div class="dot"></div><div class="dot"></div>';
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

function removeTyping(){
    const t = document.getElementById("typing");
    if(t) t.remove();
}

// Start conversation
window.onload = () => {
    addMessage("Hi 👋 I will help you book a home service.", "bot");
    setTimeout(askNextQuestion, 600);
};

function askNextQuestion(){

    showTyping();
    setTimeout(()=>{
        removeTyping();

        if(step === 0)
            addMessage("What service do you need? (plumbing / cleaning / electrician / cooking)", "bot");

        else if(step === 1)
            addMessage("Is it urgent? (yes / no)", "bot");

        else if(step === 2)
            addMessage("When should the helper arrive? (now / today / later)", "bot");

        else if(step === 3)
            addMessage("Confirm booking? (yes / no)", "bot");

    },700);
}

function resetConversation(){
    booking = {};
    step = 0;
    setTimeout(askNextQuestion,600);
}

async function sendMessage(){

    const input = document.getElementById("message");
    const msg = input.value.trim();
    if(!msg) return;

    addMessage(msg,"user");
    input.value="";

    // STEP 0 — SERVICE
    if(step === 0){
        booking.service = msg.toLowerCase();
        step++;
        askNextQuestion();
    }

    // STEP 1 — URGENCY
    else if(step === 1){
        booking.urgency = msg.toLowerCase().includes("y") ? "high" : "medium";
        step++;
        askNextQuestion();
    }

    // STEP 2 — TIME
    else if(step === 2){
        booking.time_preference = msg.toLowerCase();
        step++;
        askNextQuestion();
    }

    // STEP 3 — CONFIRM BOOKING
    else if(step === 3){

        if(!msg.toLowerCase().includes("y")){
            addMessage("Booking cancelled ❌","bot");
            resetConversation();
            return;
        }

        showTyping();

        const res = await fetch("http://127.0.0.1:8000/book",{
            method:"POST",
            headers:{"Content-Type":"application/json"},
            body:JSON.stringify({
                message: booking.service + " " + booking.urgency
            })
        });

        const data = await res.json();
        removeTyping();

        if(data.status==="confirmed"){
            addMessage(`✅ ${data.helper_details.helper_name} (${data.helper_details.rating}⭐) arriving in ${data.helper_details.eta_minutes} mins`,"bot");

            setTimeout(()=>{
                addMessage("🙏 Thank you for booking with Smart Helper!","bot");
                addMessage("Do you want to book another service? (yes / no)","bot");
                step = 4;
            },700);

        }else{
            addMessage("No helper available ❌","bot");
            resetConversation();
        }
    }

    // STEP 4 — RESTART?
    else if(step === 4){

        if(msg.toLowerCase().includes("y")){
            addMessage("Great! Let's start again 😊","bot");
            resetConversation();
        }else{
            addMessage("Have a nice day! 👋","bot");
            step = -1;
        }
    }
}
