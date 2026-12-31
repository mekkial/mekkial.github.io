// Native controls work without this file. It adds the large play button and keeps one film playing at a time.
const videos=[...document.querySelectorAll("video")];
for(const v of videos){
  const box=v.parentElement,btn=box.querySelector(".play"),err=box.querySelector(".err");
  v.controls=false;btn.hidden=false;
  const fail=()=>{btn.hidden=true;err.hidden=false};
  btn.addEventListener("click",()=>{v.controls=true;v.play().then(()=>v.focus({preventScroll:true})).catch(e=>{if(e.name==="NotAllowedError")return;if(e.name!=="AbortError")fail()})});
  v.addEventListener("play",()=>{btn.hidden=true;v.controls=true;for(const o of videos)if(o!==v)o.pause()});
  v.addEventListener("ended",()=>{if(document.fullscreenElement)document.exitFullscreen();v.controls=false;v.load();btn.hidden=false});
  v.querySelector("source").addEventListener("error",fail);
  v.addEventListener("error",fail);
}
