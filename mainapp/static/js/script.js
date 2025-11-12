let images = document.querySelectorAll(".asimages>img");

let currentIndex = 0;

setInterval(function () {
  images[currentIndex].classList.remove("active");
  currentIndex = (currentIndex + 1) % images.length;
  images[currentIndex].classList.add("active");
}, 4000);
