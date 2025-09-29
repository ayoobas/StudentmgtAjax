$(document).ready(function(){

///////To view all records
    viewallstudent()
          // Automatically include CSRF token in every AJAX request
          $.ajaxSetup({
            headers: {
                "X-CSRFToken": csrfToken  // Use the token passed from the template
            }
        });
        //////////////TO save student records
    $("#btnsave").click(function(e){
    e.preventDefault()

    let sid = $('#stuid').val()
    let name = $("#name").val()
    let email = $("#email").val()
    let course = $("#course").val()
    
    if (name == ""){
    console.log("Enter Name!");
    }
    
    else if (email == ""){
        console.log("Enter Email!");
        }
    
        else if (course == ""){
            console.log("Enter Course!");
    }
    else {
     
        mydata = {stuid:sid, name:name , email:email, course:course}
        console.log("mydata", mydata)
       let output = ""
    
        $.ajax({
            url: "/save_student/",
            type: "POST",
            data: mydata,
    
            success: function(data){
               
                x = data.student_data
                if(data.status == "saved"){
                    location.reload()
   
                }
            }   
    
        })
    }

    })
//////////////////////////Test code
$("#tbody").on("click", ".btn-edit2",function(){
    console.log("Edit button ")
    let id = $(this).attr("data-sid")
   
    mydata = {sid:id}
    mythis = $(this)
    console.log("mydata", mydata)

    $("#viewall").hide()
    
    $.ajax({
        url: '/update/',
        method: "POST",
        data: mydata,
        success: function(data){
            console.log("data_update", data)
          $("#stuid").val(data.id)
          $("#name").val(data.name)
          $("#email").val(data.email)
          $("#course").val(data.course)
    

         
        }
    })
    $("#addstudents").show()
})

    // to display the view all student
    $('#addstudentsbtn').click(function(){
     
        $('#viewall').hide()
        $('#addstudents').show()
        console.log("here")
    
    })
    
    $('#backbtn').click(function(){
        $('#viewall').show()
        $('#addstudents').hide()
    
    })
    ///////////////////View all student function 
    function viewallstudent(){
        let output2 = ""
        $.ajax({
            url: "/viewall/",
            type: "GET",
           
            success: function(data){
               console.log("check",data)
                x = data.student_data
                if(data.status == 1){
                    
                    for(i = 0 ; i< x.length; i++){
                        output2 += "<tr><td>" + [i+1] +
                        "</td><td>" + x[i].name +
                        "</td><td>" + x[i].email +
                        "</td><td>" + x[i].course +
                        "</td><td> <input type='button' value='Edit' class='btn btn-primary btn-sm btn-edit2 px-3' data-sid = "+ x[i].id + " > <input type='button' value='X' class='btn btn-danger btn-sm btn-del2 px-3' data-sid = "+ x[i].id + ">"
                    }
                    $("#tbody").html(output2)
                    // TO clear the form when submit the form
                    $("#form")[0].reset() 
                    $('#viewall').show()// to display all the records
                    $('#addstudents').hide()
                    console.log(output2)
    
                }
            }
    
        })
       
    }

       // delete function from add students
       $("#tbody").on("click", ".btn-del2",function(){
     
        let id = $(this).attr("data-sid")
      
        mydata = {sid:id}
        mythis = $(this)
        console.log("mydata", mydata)
        $.ajax({
            url: '/delete/',
            method: "POST",
            data: mydata,
            success: function(data){
                console.log("data", data)
              
                if(data.status == 1){
                   
                    $(mythis).closest("tr").fadeOut()
                }
                if(data.status == 0){
                    log("Unable to delete student")
                }
            }
        })
    })

     
    

    
    })
    