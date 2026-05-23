<?php
$server = "localhost";
$username = "root";
$pass = "";
$database = "sushma";

$conn = new mysqli($server, $username, $pass, $database);
if ($conn->connect_error) {
    die('connection error :' . $conn->connect_error);
} else {
    if (isset($_POST['submit'])) {

        $username = $_POST['username'];
        $password = $_POST['psw'];

        $stmt = "SELECT * from logins where username = '$username' and password = '$password'";

        $result = mysqli_query($conn, $stmt);

        $row = mysqli_fetch_array($result, MYSQLI_ASSOC);

        $count = mysqli_num_rows($result);

        if ($count == 1) {
            echo "<script>
            
            alert('Login successfull');
            window.location.href = 'index.html';
            </script>
            ";
        } else {

            echo "<script>
            
            alert('Invalid Credientials');
            window.location.href = 'user.html';
            </script>
            ";
        }


    }
}

?>