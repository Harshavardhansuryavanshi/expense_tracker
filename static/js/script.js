// ===============================
// Expense Tracker JavaScript
// ===============================


// Auto Hide Flash Messages

window.onload = function () {

    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function(alert){

        setTimeout(function(){

            alert.style.display = "none";

        },3000);

    });

};



// Delete Confirmation

function confirmDelete(message){

    return confirm(message || "Are you sure you want to delete this record?");

}



// Amount Validation

function validateAmount(input){

    if(input.value < 0){

        alert("Amount cannot be negative.");

        input.value = "";

        input.focus();

    }

}



// Form Validation

function validateForm(){

    let inputs = document.querySelectorAll("input[required], textarea[required], select[required]");

    for(let i=0;i<inputs.length;i++){

        if(inputs[i].value.trim()===""){

            alert("Please fill all required fields.");

            inputs[i].focus();

            return false;

        }

    }

    return true;

}



// Search Table

function searchTable(tableId,inputId){

    let input=document.getElementById(inputId);

    let filter=input.value.toUpperCase();

    let table=document.getElementById(tableId);

    let tr=table.getElementsByTagName("tr");

    for(let i=1;i<tr.length;i++){

        let td=tr[i].getElementsByTagName("td");

        let found=false;

        for(let j=0;j<td.length;j++){

            if(td[j]){

                let txt=td[j].textContent||td[j].innerText;

                if(txt.toUpperCase().indexOf(filter)>-1){

                    found=true;

                    break;

                }

            }

        }

        tr[i].style.display=found?"":"none";

    }

}



// Current Date

function setTodayDate(){

    let today=new Date().toISOString().split('T')[0];

    let dateFields=document.querySelectorAll('input[type="date"]');

    dateFields.forEach(function(field){

        if(field.value===""){

            field.value=today;

        }

    });

}



// Number Formatting

function formatCurrency(amount){

    return "₹ " + parseFloat(amount).toFixed(2);

}



// Dashboard Greeting

function greeting(){

    let hour=new Date().getHours();

    let msg="";

    if(hour<12){

        msg="Good Morning";

    }

    else if(hour<17){

        msg="Good Afternoon";

    }

    else{

        msg="Good Evening";

    }

    let greet=document.getElementById("greeting");

    if(greet){

        greet.innerHTML=msg;

    }

}



// Run Functions

document.addEventListener("DOMContentLoaded",function(){

    setTodayDate();

    greeting();

});