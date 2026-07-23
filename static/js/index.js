const sidebarToggle = document.querySelector('#sidebarToggle')
const sidebar = document.querySelector('.sidebar')
const mainContent = document.querySelector(".main-content");
const dashboardWrapper= document.querySelector(".dashboard-wrapper");
const footer = document.querySelector(".footer");



sidebarToggle.addEventListener("click",(event)=>{
    event.stopPropagation();
    if(window.innerWidth >= 992){
            sidebar.classList.toggle('collapsed');
            mainContent.classList.toggle("collapsed");            
            footer.classList.toggle("collapsed");            
            return;
    }
    else{
            sidebar.classList.toggle('show');
            return;
        }
});

document.addEventListener("click", (event) => {

    if (window.innerWidth >= 992) return;

    const clickedSidebar = sidebar.contains(event.target);
    const clickedToggle = sidebarToggle.contains(event.target);

    if (clickedSidebar || clickedToggle) {
        return;
    }

    sidebar.classList.remove("show");

});