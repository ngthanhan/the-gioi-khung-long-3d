# Thư mục `images/` — Thay thế hình ảnh cho cả 100 loài khủng long

Chỉ cần **thả file ảnh mới vào thẳng thư mục `images/`** này rồi tải lại trang web (`F5`) — trang web (`index.html` và 5 trang `trang-1..5.html`) sẽ **tự động ưu tiên dùng ảnh mới** thay cho hình nhúng sẵn, **không cần chạy script**.

## 📌 Cách dùng nhanh
1. **Định dạng hỗ trợ:** `.webp`, `.png`, `.jpg`, `.jpeg`, `.svg` (khuyên dùng **tỉ lệ vuông 1:1** và **tên file chữ thường** để chạy đúng cả trên Windows lẫn GitHub Pages).
2. **Quy ước đặt tên file** (hệ thống tự nhận cả 3 kiểu dưới đây, ưu tiên từ trên xuống):
   - **Khuyên dùng** (khớp `PROMPTS_87_KHUNG_LONG_3D.md`): `08-baryonyx.jpg`, `01-trex.png`, `100-deinocheirus.webp`
   - **Theo ID tiếng Anh:** `baryonyx.jpg`, `trex.png`
   - **Theo số thứ tự:** `08.jpg`, `01.png`, `100.webp`
3. **Lưu ý khi thay nhiều lần:** Mỗi loài chỉ nên để **1 file ảnh** trong `images/` (nếu đổi từ `.jpg` sang `.png` thì xóa file cũ cùng loài để tránh nhận nhầm bản cũ).
4. **13 ảnh Pixar mẫu hiện có:** Đã xuất sẵn vào thư mục con [`mau-pixar-13/`](./mau-pixar-13/) để xem trước hoặc dùng làm ảnh tham chiếu phong cách (*Style Reference*) khi tạo ảnh mới — các file trong thư mục con này **không** tự ghi đè cho đến khi bạn chép/lưu bản mới ra thẳng `images/`.
5. **Nếu dùng GitHub Pages:** Sau khi thêm ảnh vào `images/`, nhớ `git add images/`, commit và push lên GitHub.

## ⚡ Bản ảnh nhẹ cho web (`images/web/`)
Ảnh gốc PNG 2048x2048 nặng ~5–6 MB/ảnh. Trang web dùng bản WebP 1024x1024 (~25 KB/ảnh) trong `images/web/` và tải trước toàn bộ ảnh nên hiện ngay. Mỗi khi thêm hoặc thay ảnh trong `images/`, chạy:

```
python3 scripts/tao_anh_web.py
```

Script tạo bản WebP và cập nhật danh sách ảnh (`EXT_IMG_MANIFEST`) trong `index.html` và 5 trang `trang-*.html`. Nếu chưa chạy script, ảnh mới đặt tên chuẩn `NN-id.png` vẫn hiện được nhưng tải chậm hơn.

## 📋 Danh sách tên file chuẩn cho 100 loài

| # | Tên file gợi ý (nhận `.webp/.png/.jpg/.jpeg/.svg`) | ID thay thế ngắn | Tên Tiếng Việt | Tên Tiếng Anh | Ảnh gốc trong HTML |
| - | --- | --- | --- | --- | --- |
| 01 | `01-trex.jpg` | `trex.*` hoặc `01.*` | Khủng long bạo chúa | T-Rex | Pixar 3D (WebP) |
| 02 | `02-velociraptor.jpg` | `velociraptor.*` hoặc `02.*` | Khủng long chạy nhanh | Velociraptor | Pixar 3D (WebP) |
| 03 | `03-spinosaurus.jpg` | `spinosaurus.*` hoặc `03.*` | Khủng long vây buồm | Spinosaurus | Pixar 3D (WebP) |
| 04 | `04-allosaurus.jpg` | `allosaurus.*` hoặc `04.*` | Khủng long sừng mắt | Allosaurus | Pixar 3D (WebP) |
| 05 | `05-carnotaurus.jpg` | `carnotaurus.*` hoặc `05.*` | Khủng long sừng bò | Carnotaurus | Pixar 3D (WebP) |
| 06 | `06-dilophosaurus.jpg` | `dilophosaurus.*` hoặc `06.*` | Khủng long hai mào | Dilophosaurus | Pixar 3D (WebP) |
| 07 | `07-giganotosaurus.jpg` | `giganotosaurus.*` hoặc `07.*` | Khủng long khổng lồ phương Nam | Giganotosaurus | Pixar 3D (WebP) |
| 08 | `08-baryonyx.jpg` | `baryonyx.*` hoặc `08.*` | Khủng long móng vuốt lớn | Baryonyx | Minh họa SVG |
| 09 | `09-ceratosaurus.jpg` | `ceratosaurus.*` hoặc `09.*` | Khủng long sừng mũi | Ceratosaurus | Pixar 3D (WebP) |
| 10 | `10-compsognathus.jpg` | `compsognathus.*` hoặc `10.*` | Khủng long tí hon | Compsognathus | Minh họa SVG |
| 11 | `11-deinonychus.jpg` | `deinonychus.*` hoặc `11.*` | Khủng long vuốt cong | Deinonychus | Minh họa SVG |
| 12 | `12-utahraptor.jpg` | `utahraptor.*` hoặc `12.*` | Khủng long lông vũ nhanh | Utahraptor | Minh họa SVG |
| 13 | `13-carcharodontosaurus.jpg` | `carcharodontosaurus.*` hoặc `13.*` | Khủng long răng cá mập | Carcharodontosaurus | Minh họa SVG |
| 14 | `14-suchomimus.jpg` | `suchomimus.*` hoặc `14.*` | Khủng long mõm cá sấu | Suchomimus | Minh họa SVG |
| 15 | `15-acrocanthosaurus.jpg` | `acrocanthosaurus.*` hoặc `15.*` | Khủng long sống lưng cao | Acrocanthosaurus | Minh họa SVG |
| 16 | `16-albertosaurus.jpg` | `albertosaurus.*` hoặc `16.*` | Khủng long anh em T-Rex | Albertosaurus | Minh họa SVG |
| 17 | `17-tarbosaurus.jpg` | `tarbosaurus.*` hoặc `17.*` | Khủng long bạo chúa châu Á | Tarbosaurus | Minh họa SVG |
| 18 | `18-coelophysis.jpg` | `coelophysis.*` hoặc `18.*` | Khủng long thon dài | Coelophysis | Minh họa SVG |
| 19 | `19-herrerasaurus.jpg` | `herrerasaurus.*` hoặc `19.*` | Khủng long cổ xưa | Herrerasaurus | Minh họa SVG |
| 20 | `20-majungasaurus.jpg` | `majungasaurus.*` hoặc `20.*` | Khủng long sừng tròn | Majungasaurus | Minh họa SVG |
| 21 | `21-brachiosaurus.jpg` | `brachiosaurus.*` hoặc `21.*` | Khủng long cổ dài | Brachiosaurus | Pixar 3D (WebP) |
| 22 | `22-diplodocus.jpg` | `diplodocus.*` hoặc `22.*` | Khủng long đuôi roi | Diplodocus | Minh họa SVG |
| 23 | `23-apatosaurus.jpg` | `apatosaurus.*` hoặc `23.*` | Khủng long cổ mập | Apatosaurus | Minh họa SVG |
| 24 | `24-brontosaurus.jpg` | `brontosaurus.*` hoặc `24.*` | Khủng long sấm sét | Brontosaurus | Minh họa SVG |
| 25 | `25-argentinosaurus.jpg` | `argentinosaurus.*` hoặc `25.*` | Khủng long siêu khổng lồ | Argentinosaurus | Minh họa SVG |
| 26 | `26-amargasaurus.jpg` | `amargasaurus.*` hoặc `26.*` | Khủng long gai cổ | Amargasaurus | Minh họa SVG |
| 27 | `27-camarasaurus.jpg` | `camarasaurus.*` hoặc `27.*` | Khủng long đầu vuông | Camarasaurus | Minh họa SVG |
| 28 | `28-mamenchisaurus.jpg` | `mamenchisaurus.*` hoặc `28.*` | Khủng long cổ siêu dài | Mamenchisaurus | Minh họa SVG |
| 29 | `29-saltasaurus.jpg` | `saltasaurus.*` hoặc `29.*` | Khủng long cổ dài mặc giáp | Saltasaurus | Minh họa SVG |
| 30 | `30-nigersaurus.jpg` | `nigersaurus.*` hoặc `30.*` | Khủng long miệng rộng | Nigersaurus | Minh họa SVG |
| 31 | `31-dreadnoughtus.jpg` | `dreadnoughtus.*` hoặc `31.*` | Khủng long không biết sợ | Dreadnoughtus | Minh họa SVG |
| 32 | `32-patagotitan.jpg` | `patagotitan.*` hoặc `32.*` | Khủng long khổng lồ hiền hòa | Patagotitan | Minh họa SVG |
| 33 | `33-giraffatitan.jpg` | `giraffatitan.*` hoặc `33.*` | Khủng long hươu cao cổ | Giraffatitan | Minh họa SVG |
| 34 | `34-plateosaurus.jpg` | `plateosaurus.*` hoặc `34.*` | Khủng long cổ dài nhỏ | Plateosaurus | Minh họa SVG |
| 35 | `35-shunosaurus.jpg` | `shunosaurus.*` hoặc `35.*` | Khủng long đuôi chùy cổ dài | Shunosaurus | Minh họa SVG |
| 36 | `36-alamosaurus.jpg` | `alamosaurus.*` hoặc `36.*` | Khủng long A-la-mô | Alamosaurus | Minh họa SVG |
| 37 | `37-titanosaurus.jpg` | `titanosaurus.*` hoặc `37.*` | Khủng long Ti-tan | Titanosaurus | Minh họa SVG |
| 38 | `38-barosaurus.jpg` | `barosaurus.*` hoặc `38.*` | Khủng long cổ vươn cao | Barosaurus | Minh họa SVG |
| 39 | `39-cetiosaurus.jpg` | `cetiosaurus.*` hoặc `39.*` | Khủng long cá voi đất liền | Cetiosaurus | Minh họa SVG |
| 40 | `40-europasaurus.jpg` | `europasaurus.*` hoặc `40.*` | Khủng long cổ dài tí hon | Europasaurus | Minh họa SVG |
| 41 | `41-triceratops.jpg` | `triceratops.*` hoặc `41.*` | Khủng long ba sừng | Triceratops | Pixar 3D (WebP) |
| 42 | `42-stegosaurus.jpg` | `stegosaurus.*` hoặc `42.*` | Khủng long vây kiếm | Stegosaurus | Pixar 3D (WebP) |
| 43 | `43-ankylosaurus.jpg` | `ankylosaurus.*` hoặc `43.*` | Khủng long giáp sắt | Ankylosaurus | Pixar 3D (WebP) |
| 44 | `44-styracosaurus.jpg` | `styracosaurus.*` hoặc `44.*` | Khủng long vương miện sừng | Styracosaurus | Minh họa SVG |
| 45 | `45-pachyrhinosaurus.jpg` | `pachyrhinosaurus.*` hoặc `45.*` | Khủng long mũi u tròn | Pachyrhinosaurus | Minh họa SVG |
| 46 | `46-protoceratops.jpg` | `protoceratops.*` hoặc `46.*` | Khủng long khiên nhỏ | Protoceratops | Minh họa SVG |
| 47 | `47-pachycephalosaurus.jpg` | `pachycephalosaurus.*` hoặc `47.*` | Khủng long đầu cứng | Pachycephalosaurus | Minh họa SVG |
| 48 | `48-kentrosaurus.jpg` | `kentrosaurus.*` hoặc `48.*` | Khủng long nhiều gai nhọn | Kentrosaurus | Minh họa SVG |
| 49 | `49-euoplocephalus.jpg` | `euoplocephalus.*` hoặc `49.*` | Khủng long áo giáp dày | Euoplocephalus | Minh họa SVG |
| 50 | `50-nodosaurus.jpg` | `nodosaurus.*` hoặc `50.*` | Khủng long lưng gai tròn | Nodosaurus | Minh họa SVG |
| 51 | `51-polacanthus.jpg` | `polacanthus.*` hoặc `51.*` | Khủng long gai vai | Polacanthus | Minh họa SVG |
| 52 | `52-tuojiangosaurus.jpg` | `tuojiangosaurus.*` hoặc `52.*` | Khủng long vây tam giác | Tuojiangosaurus | Minh họa SVG |
| 53 | `53-chasmosaurus.jpg` | `chasmosaurus.*` hoặc `53.*` | Khủng long khiên lớn | Chasmosaurus | Minh họa SVG |
| 54 | `54-pentaceratops.jpg` | `pentaceratops.*` hoặc `54.*` | Khủng long năm sừng | Pentaceratops | Minh họa SVG |
| 55 | `55-centrosaurus.jpg` | `centrosaurus.*` hoặc `55.*` | Khủng long một sừng mũi | Centrosaurus | Minh họa SVG |
| 56 | `56-torosaurus.jpg` | `torosaurus.*` hoặc `56.*` | Khủng long khiên khổng lồ | Torosaurus | Minh họa SVG |
| 57 | `57-stygimoloch.jpg` | `stygimoloch.*` hoặc `57.*` | Khủng long đầu gai xinh | Stygimoloch | Minh họa SVG |
| 58 | `58-dracorex.jpg` | `dracorex.*` hoặc `58.*` | Khủng long rồng nhỏ | Dracorex | Minh họa SVG |
| 59 | `59-minmi.jpg` | `minmi.*` hoặc `59.*` | Khủng long giáp bé xíu | Minmi | Minh họa SVG |
| 60 | `60-huayangosaurus.jpg` | `huayangosaurus.*` hoặc `60.*` | Khủng long vây nhỏ | Huayangosaurus | Minh họa SVG |
| 61 | `61-parasaurolophus.jpg` | `parasaurolophus.*` hoặc `61.*` | Khủng long mào kèn | Parasaurolophus | Minh họa SVG |
| 62 | `62-iguanodon.jpg` | `iguanodon.*` hoặc `62.*` | Khủng long ngón cái | Iguanodon | Minh họa SVG |
| 63 | `63-corythosaurus.jpg` | `corythosaurus.*` hoặc `63.*` | Khủng long mũ sắt | Corythosaurus | Minh họa SVG |
| 64 | `64-maiasaura.jpg` | `maiasaura.*` hoặc `64.*` | Khủng long mẹ hiền | Maiasaura | Minh họa SVG |
| 65 | `65-edmontosaurus.jpg` | `edmontosaurus.*` hoặc `65.*` | Khủng long mỏ vịt | Edmontosaurus | Minh họa SVG |
| 66 | `66-lambeosaurus.jpg` | `lambeosaurus.*` hoặc `66.*` | Khủng long mào rìu | Lambeosaurus | Minh họa SVG |
| 67 | `67-gallimimus.jpg` | `gallimimus.*` hoặc `67.*` | Khủng long đà điểu | Gallimimus | Minh họa SVG |
| 68 | `68-struthiomimus.jpg` | `struthiomimus.*` hoặc `68.*` | Khủng long chạy gió | Struthiomimus | Minh họa SVG |
| 69 | `69-ornithomimus.jpg` | `ornithomimus.*` hoặc `69.*` | Khủng long giống chim | Ornithomimus | Minh họa SVG |
| 70 | `70-psittacosaurus.jpg` | `psittacosaurus.*` hoặc `70.*` | Khủng long mỏ vẹt | Psittacosaurus | Minh họa SVG |
| 71 | `71-ouranosaurus.jpg` | `ouranosaurus.*` hoặc `71.*` | Khủng long buồm ăn cỏ | Ouranosaurus | Minh họa SVG |
| 72 | `72-hypsilophodon.jpg` | `hypsilophodon.*` hoặc `72.*` | Khủng long nhảy nhỏ | Hypsilophodon | Minh họa SVG |
| 73 | `73-dryosaurus.jpg` | `dryosaurus.*` hoặc `73.*` | Khủng long rừng sồi | Dryosaurus | Minh họa SVG |
| 74 | `74-muttaburrasaurus.jpg` | `muttaburrasaurus.*` hoặc `74.*` | Khủng long mũi phồng | Muttaburrasaurus | Minh họa SVG |
| 75 | `75-tenontosaurus.jpg` | `tenontosaurus.*` hoặc `75.*` | Khủng long đuôi dài | Tenontosaurus | Minh họa SVG |
| 76 | `76-saurolophus.jpg` | `saurolophus.*` hoặc `76.*` | Khủng long mào nhọn | Saurolophus | Minh họa SVG |
| 77 | `77-tsintaosaurus.jpg` | `tsintaosaurus.*` hoặc `77.*` | Khủng long kỳ lân | Tsintaosaurus | Minh họa SVG |
| 78 | `78-camptosaurus.jpg` | `camptosaurus.*` hoặc `78.*` | Khủng long lưng cong | Camptosaurus | Minh họa SVG |
| 79 | `79-leaellynasaura.jpg` | `leaellynasaura.*` hoặc `79.*` | Khủng long mắt to | Leaellynasaura | Minh họa SVG |
| 80 | `80-heterodontosaurus.jpg` | `heterodontosaurus.*` hoặc `80.*` | Khủng long răng xinh | Heterodontosaurus | Minh họa SVG |
| 81 | `81-pteranodon.jpg` | `pteranodon.*` hoặc `81.*` | Khủng long bay | Pteranodon | Pixar 3D (WebP) |
| 82 | `82-pterodactylus.jpg` | `pterodactylus.*` hoặc `82.*` | Khủng long cánh da | Pterodactyl | Minh họa SVG |
| 83 | `83-quetzalcoatlus.jpg` | `quetzalcoatlus.*` hoặc `83.*` | Khủng long bay khổng lồ | Quetzalcoatlus | Minh họa SVG |
| 84 | `84-dimorphodon.jpg` | `dimorphodon.*` hoặc `84.*` | Khủng long bay đầu to | Dimorphodon | Minh họa SVG |
| 85 | `85-rhamphorhynchus.jpg` | `rhamphorhynchus.*` hoặc `85.*` | Khủng long bay đuôi dài | Rhamphorhynchus | Minh họa SVG |
| 86 | `86-tapejara.jpg` | `tapejara.*` hoặc `86.*` | Khủng long bay mào cầu vồng | Tapejara | Minh họa SVG |
| 87 | `87-mosasaurus.jpg` | `mosasaurus.*` hoặc `87.*` | Khủng long biển khổng lồ | Mosasaurus | Minh họa SVG |
| 88 | `88-plesiosaurus.jpg` | `plesiosaurus.*` hoặc `88.*` | Khủng long biển cổ dài | Plesiosaurus | Minh họa SVG |
| 89 | `89-elasmosaurus.jpg` | `elasmosaurus.*` hoặc `89.*` | Khủng long cổ dài đại dương | Elasmosaurus | Minh họa SVG |
| 90 | `90-ichthyosaurus.jpg` | `ichthyosaurus.*` hoặc `90.*` | Khủng long cá heo | Ichthyosaurus | Minh họa SVG |
| 91 | `91-liopleurodon.jpg` | `liopleurodon.*` hoặc `91.*` | Khủng long bốn vây biển | Liopleurodon | Minh họa SVG |
| 92 | `92-kronosaurus.jpg` | `kronosaurus.*` hoặc `92.*` | Khủng long biển cổ ngắn | Kronosaurus | Minh họa SVG |
| 93 | `93-archaeopteryx.jpg` | `archaeopteryx.*` hoặc `93.*` | Khủng long chim cổ đại | Archaeopteryx | Minh họa SVG |
| 94 | `94-microraptor.jpg` | `microraptor.*` hoặc `94.*` | Khủng long bốn cánh nhỏ | Microraptor | Minh họa SVG |
| 95 | `95-oviraptor.jpg` | `oviraptor.*` hoặc `95.*` | Khủng long ôm trứng | Oviraptor | Minh họa SVG |
| 96 | `96-therizinosaurus.jpg` | `therizinosaurus.*` hoặc `96.*` | Khủng long móng dài lông mềm | Therizinosaurus | Minh họa SVG |
| 97 | `97-troodon.jpg` | `troodon.*` hoặc `97.*` | Khủng long thông minh | Troodon | Minh họa SVG |
| 98 | `98-sinosauropteryx.jpg` | `sinosauropteryx.*` hoặc `98.*` | Khủng long đuôi sọc cam | Sinosauropteryx | Minh họa SVG |
| 99 | `99-dimetrodon.jpg` | `dimetrodon.*` hoặc `99.*` | Thằn lằn buồm cổ đại | Dimetrodon | Minh họa SVG |
| 100 | `100-deinocheirus.jpg` | `deinocheirus.*` hoặc `100.*` | Khủng long lông xù lưng gù | Deinocheirus | Minh họa SVG |
