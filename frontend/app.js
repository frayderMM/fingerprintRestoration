async function upload() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];
    if (!file) {
        alert('Please select a file');
        return;
    }
    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('http://localhost:8000/api/reconstruct', {
            method: 'POST',
            body: formData
        });
        const result = await response.json();
        document.getElementById('result').innerHTML = `<img src="data:image/png;base64,${result.reconstructed_image}" alt="Reconstructed Fingerprint">`;
    } catch (error) {
        console.error('Error:', error);
        document.getElementById('result').innerHTML = 'Error reconstructing fingerprint';
    }
}