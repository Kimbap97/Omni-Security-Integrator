// api/bridge.php
<?php
if ($_POST['secret_key'] === 'AUDIT_2026') {
    $service = $_POST['service'];
    $status = $_POST['status'];
    // Aquí podrías procesar o guardar temporalmente
    echo "Datos recibidos correctamente para: " . $service;
}
?>