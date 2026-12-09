document.querySelectorAll('form.needs').forEach(function(f){
 var box=f.parentNode.querySelector('.summary'),pre=box.querySelector('pre'),send=box.querySelector('.send');
 var labels={nama:'Nama',pemohon:'Jenis pemohon',fungsi:'Fungsi bangunan',kecamatan:'Kecamatan',luas:'Perkiraan luas (m²)',lantai:'Jumlah lantai',lahan:'Status lahan',izin:'Izin yang sudah ada',gambar:'Gambar bangunan',waktu:'Target waktu',catatan:'Catatan'};
 f.addEventListener('submit',function(ev){ev.preventDefault();
  var d=new FormData(f),lines=['Halo PBG Center Bogor, saya ingin konsultasi: '+f.dataset.service];
  Object.keys(labels).forEach(function(k){var v=(d.get(k)||'').toString().trim();if(v)lines.push(labels[k]+': '+v)});
  var t=lines.join('\n');pre.textContent=t;send.href='https://wa.me/6285956584400?text='+encodeURIComponent(t);
  f.hidden=true;box.hidden=false;box.scrollIntoView({behavior:'smooth',block:'center'});});
 box.querySelector('.edit').addEventListener('click',function(){box.hidden=true;f.hidden=false;});
});
