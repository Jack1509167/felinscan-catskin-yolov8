// FelinScan — interaksi sisi klien: unggah foto, kamera langsung, pratinjau, slider
(function () {
  const fileInput = document.getElementById("file-input");
  const dropzone = document.getElementById("dropzone");
  const dzLabel = document.getElementById("dz-label");
  const previewWrap = document.getElementById("preview-wrap");
  const previewImg = document.getElementById("preview-img");
  const previewName = document.getElementById("preview-name");
  const confInput = document.getElementById("confidence");
  const confValue = document.getElementById("conf-value");
  const submitBtn = document.getElementById("submit-btn");

  const tabUpload = document.getElementById("tab-upload");
  const tabCamera = document.getElementById("tab-camera");
  const panelUpload = document.getElementById("panel-upload");
  const panelCamera = document.getElementById("panel-camera");

  const video = document.getElementById("camera-video");
  const canvas = document.getElementById("camera-canvas");
  const btnStartCamera = document.getElementById("btn-start-camera");
  const btnCapture = document.getElementById("btn-capture");
  const btnRetake = document.getElementById("btn-retake");
  const camPlaceholder = document.getElementById("camera-placeholder");
  const recDot = document.getElementById("rec-dot");
  const camHint = document.getElementById("camera-hint");

  let currentStream = null;

  // ------------------------------------------------------------------
  // Slider ambang keyakinan
  // ------------------------------------------------------------------
  if (confInput && confValue) {
    const updateConf = () => {
      confValue.textContent = Math.round(confInput.value * 100) + "%";
    };
    confInput.addEventListener("input", updateConf);
    updateConf();
  }

  // ------------------------------------------------------------------
  // Util: tampilkan pratinjau umum + aktifkan tombol submit
  // ------------------------------------------------------------------
  function showPreview(file) {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = function (e) {
      previewImg.src = e.target.result;
      previewName.textContent = file.name || "foto-kamera.jpg";
      previewWrap.style.display = "block";
      if (submitBtn) submitBtn.disabled = false;
    };
    reader.readAsDataURL(file);
  }

  function hidePreview() {
    previewWrap.style.display = "none";
    previewImg.src = "";
    previewName.textContent = "";
    if (submitBtn) submitBtn.disabled = true;
  }

  // ------------------------------------------------------------------
  // Mode: Unggah dari perangkat
  // ------------------------------------------------------------------
  if (fileInput) {
    fileInput.addEventListener("change", function () {
      if (fileInput.files && fileInput.files[0]) {
        showPreview(fileInput.files[0]);
        if (dzLabel) dzLabel.textContent = "Foto siap dianalisis";
      }
    });
  }

  if (dropzone) {
    ["dragenter", "dragover"].forEach((evt) => {
      dropzone.addEventListener(evt, function (e) {
        e.preventDefault();
        dropzone.classList.add("dragover");
      });
    });
    ["dragleave", "drop"].forEach((evt) => {
      dropzone.addEventListener(evt, function (e) {
        e.preventDefault();
        dropzone.classList.remove("dragover");
      });
    });
    dropzone.addEventListener("drop", function (e) {
      const file = e.dataTransfer.files[0];
      if (file) {
        fileInput.files = e.dataTransfer.files;
        showPreview(file);
        if (dzLabel) dzLabel.textContent = "Foto siap dianalisis";
      }
    });
  }

  // ------------------------------------------------------------------
  // Tab switching
  // ------------------------------------------------------------------
  function setMode(mode) {
    const isCamera = mode === "camera";
    tabUpload.classList.toggle("active", !isCamera);
    tabCamera.classList.toggle("active", isCamera);
    panelUpload.style.display = isCamera ? "none" : "block";
    panelCamera.style.display = isCamera ? "block" : "none";

    if (!isCamera) {
      stopCamera();
    }
  }

  if (tabUpload && tabCamera) {
    tabUpload.addEventListener("click", () => setMode("upload"));
    tabCamera.addEventListener("click", () => setMode("camera"));
  }

  // ------------------------------------------------------------------
  // Mode: Kamera langsung
  // ------------------------------------------------------------------
  function stopCamera() {
    if (currentStream) {
      currentStream.getTracks().forEach((t) => t.stop());
      currentStream = null;
    }
    if (video) video.removeAttribute("data-active");
    if (recDot) recDot.style.display = "none";
  }

  async function startCamera() {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      camHint.textContent = "Browser ini tidak mendukung akses kamera. Gunakan opsi Unggah Foto sebagai gantinya.";
      camHint.style.color = "var(--coral)";
      return;
    }
    try {
      currentStream = await navigator.mediaDevices.getUserMedia({
        video: { facingMode: "environment" },
        audio: false,
      });
      video.srcObject = currentStream;
      video.setAttribute("data-active", "true");
      camPlaceholder.style.display = "none";
      recDot.style.display = "flex";
      btnStartCamera.style.display = "none";
      btnCapture.style.display = "inline-flex";
      btnRetake.style.display = "none";
      video.style.display = "block";
      canvas.style.display = "none";
    } catch (err) {
      camHint.textContent = "Tidak bisa mengakses kamera. Pastikan Anda memberi izin akses kamera pada browser.";
      camHint.style.color = "var(--coral)";
    }
  }

  function capturePhoto() {
    const w = video.videoWidth || 640;
    const h = video.videoHeight || 480;
    canvas.width = w;
    canvas.height = h;
    const ctx = canvas.getContext("2d");
    ctx.drawImage(video, 0, 0, w, h);

    canvas.toBlob(
      function (blob) {
        if (!blob) return;
        const fileName = "kamera_" + Date.now() + ".jpg";
        const capturedFile = new File([blob], fileName, { type: "image/jpeg" });
        const dt = new DataTransfer();
        dt.items.add(capturedFile);
        fileInput.files = dt.files;
        showPreview(capturedFile);

        // tampilkan hasil jepretan menggantikan video
        video.style.display = "none";
        canvas.style.display = "block";
        recDot.style.display = "none";
        btnCapture.style.display = "none";
        btnRetake.style.display = "inline-flex";

        // hentikan stream kamera setelah diambil untuk menghemat daya
        if (currentStream) {
          currentStream.getTracks().forEach((t) => t.stop());
          currentStream = null;
        }
      },
      "image/jpeg",
      0.92
    );
  }

  function retakePhoto() {
    canvas.style.display = "none";
    video.style.display = "block";
    btnRetake.style.display = "none";
    hidePreview();
    startCamera();
  }

  if (btnStartCamera) btnStartCamera.addEventListener("click", startCamera);
  if (btnCapture) btnCapture.addEventListener("click", capturePhoto);
  if (btnRetake) btnRetake.addEventListener("click", retakePhoto);

  // hentikan kamera saat pengguna berpindah halaman
  window.addEventListener("beforeunload", stopCamera);
})();
