<?php

include ("logindb.php");
$server = "localhost";
$username = "root";
$pass = "";
$database = "sushma";

$conn = new mysqli($server, $username, $pass, $database);
if ($conn->connect_error) {
    die('connection error :' . $conn->connect_error);
} else {
    $firstname = $_POST['fn'];
    $lastname = $_POST['ln'];
    $username = $_POST['username'];
    $password = $_POST['psw'];
    $confirmpassword = $_POST['cpsw'];
    
    if($confirmpassword === $password){

        $stmt = $conn->prepare("insert into logins(firstname,lastname,username,Password,confirmpassword) values(?,?,?,?,?)");
    
        $stmt->bind_param('sssss', $firstname, $lastname, $username, $password, $confirmpassword);
    
        $stmt->execute();
        echo "Registration Successfull";
    
        $stmt->close();
        $conn->close(); // Close database connection
    
        echo "<script>alert('Registration Successful');
        window.location.href = 'user.html';
        </script>";
        // Redirect to top.html
    
        exit;
    }
    else{
        echo "<script>alert('passwords dont match');
        window.location.href = 'signup.html';
        </script>";
    }

}
// header("Loaction : top.html")


?>