function openPopup(src) {
    var modal = document.getElementById("imageModal");
    var popupImg = document.getElementById("popupImg");
    

    modal.style.display = "flex";
    

    popupImg.src = src;
}


function closePopup() {
    
    var modal = document.getElementById("imageModal");
    
    
    modal.style.display = "none";
}