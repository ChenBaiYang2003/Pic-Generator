document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('generator-form');
    const imageInput = document.getElementById('user-image');
    const uploadArea = document.getElementById('upload-area');
    const imagePreview = document.getElementById('image-preview');
    const uploadContent = document.querySelector('.upload-content');

    const sections = {
        input: document.getElementById('input-section'),
        loading: document.getElementById('loading-section'),
        result: document.getElementById('result-section')
    };

    const resultImage = document.getElementById('result-image');
    const promptDisplay = document.getElementById('prompt-display');
    const resetBtn = document.getElementById('reset-btn');
    const downloadBtn = document.getElementById('download-btn');

    // Drag and Drop functionality
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        uploadArea.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        uploadArea.addEventListener(eventName, () => uploadArea.classList.add('dragover'), false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        uploadArea.addEventListener(eventName, () => uploadArea.classList.remove('dragover'), false);
    });

    uploadArea.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;
        if (files && files[0]) {
            imageInput.files = files;
            handleImagePreview(files[0]);
        }
    }, false);

    // Click upload
    imageInput.addEventListener('change', function() {
        if (this.files && this.files[0]) {
            handleImagePreview(this.files[0]);
        }
    });

    function handleImagePreview(file) {
        // Validate size (5MB)
        if (file.size > 5 * 1024 * 1024) {
            alert('图片过大，请上传 5MB 以内的图片');
            imageInput.value = '';
            return;
        }

        const reader = new FileReader();
        reader.onload = function(e) {
            imagePreview.src = e.target.result;
            imagePreview.classList.remove('hidden');
            uploadContent.classList.add('hidden');
        }
        reader.readAsDataURL(file);
    }

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const movieName = document.getElementById('movie-name').value;
        if (!imageInput.files[0] || !movieName) {
            alert('请上传照片并输入电影名');
            return;
        }

        switchSection('loading');

        try {
            const formData = new FormData();
            formData.append('movie_name', movieName);
            formData.append('image', imageInput.files[0]);

            const response = await fetch('/api/generate', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errData = await response.json();
                throw new Error(errData.detail || '生成失败');
            }

            const data = await response.json();
            
            // Render Result
            resultImage.src = data.image_url;
            promptDisplay.textContent = data.prompt;
            downloadBtn.href = data.image_url;
            
            switchSection('result');
            
        } catch (error) {
            console.error(error);
            alert('发生错误：' + error.message);
            switchSection('input');
        }
    });

    resetBtn.addEventListener('click', () => {
        form.reset();
        imagePreview.src = '';
        imagePreview.classList.add('hidden');
        uploadContent.classList.remove('hidden');
        switchSection('input');
    });

    function switchSection(targetSection) {
        Object.keys(sections).forEach(key => {
            if (key === targetSection) {
                sections[key].classList.remove('hidden');
            } else {
                sections[key].classList.add('hidden');
            }
        });
    }
});
