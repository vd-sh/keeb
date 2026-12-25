>**16 December 2026** <br>
>**Journal 1** <br>
>**~1h** <br><br>
>Made a draft design of my keyboard in excalidraw. It has the pico in the top-right corner for an easy acces to the pico port. Also has a rotary encoder, currently the position is tentative but still it looks good.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-205956.png" alt="Journal Entry 1a" width="500">
>
<br>

>**16 December 2026** <br>
>**Journal 2** <br>
>**~1h 20m** <br><br>
>Made a new KiCad project and installed the marbastlib library from plugin and content manager. I put together the matrix to figure out my row/column routing and see where every switch connects.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-233840.png" alt="Journal Entry 2a" width="500">
>
<br>

>**17 December 2026** <br>
>**Journal 3** <br>
>**~1h 45m** <br><br>
>I put together the KiCad schematic using my layout diagram as a guide. I connected each switch and diode into the matrix, then wired the rows and columns back to the Pico with net labels. I added the rotary encoder connections too, and used the annotation tool to label the components. A quick check with the net highlight tool helped me make sure everything was connected.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-234037.png" alt="Journal Entry 3a" width="500">
>
<br>

>**17 December 2026** <br>
>**Journal 4** <br>
>**~1h 55m** <br><br>
>Next I assigned footprints to all the components. Finding the right KiCad footprint for the rotary encoder took some digging, and I had to check the stabilizer sizes too. A few are using 2.25u footprints instead of the 2.5u ones I wanted, so I'll check their fit and alignment as I work on the layout.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-234136.png" alt="Journal Entry 4a" width="500">
>
<br>

>**18 December 2026** <br>
>**Journal 5** <br>
>**~2h 45m** <br><br>
>I started placing everything on the PCB, but the non-ortholinear layout made it hard to keep the footprints on the grid. I ended up placing them by hand and restarting the layout a few times. I also fixed a couple of coordinate mistakes and made the board 0.25u wider after I couldn't find 2.5u stabilizers. After shifting the parts around, I got the switches in the top two rows placed. Hopefully the rest goes a bit faster now.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-234556.png" alt="Journal Entry 5a" width="500">
>
<br>

>**18 December 2026** <br>
>**Journal 6** <br>
>**~1h 20m** <br><br>
> Wrapped up switch placement after a ton of grid math and resizing. Due to a lack of 2.5u stabilizers in the library, the layout gained an extra 0.25u in width, making keys like Enter and Right Control a bit wider. PCB assembly is proving to be way harder than I expected and the initial mess of routing lines was pretty overwhelming, but I'm slowly getting the hang of it.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-234651.png" alt="Journal Entry 6a" width="500">
>
<br>

>**18 December 2026** <br>
>**Journal 7** <br>
>**~1h 30m** <br><br>
> After untangling a few schematic annotation mix-ups that messed with my diode naming, I finally got all the diodes neatly lined up on the middle-right edge of each switch. Dropped the stabilizers right onto the switches, locked the rotary encoder at the right side, and trimmed the PCB outline to fit everything cleanly.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-234750.png" alt="Journal Entry 7a" width="500">
>
<br>

>**19 December 2026** <br>
>**Journal 8** <br>
>**~1h 45m** <br><br>
> Just wrapped up the front copper routing! It was way tougher than expected since my initial Pico pinout wasn't super routing friendly, and I actually had to scrap my first attempt midway through. After rearranging things, I finally got a clean layout working. Right now, the front layer handles the rotary encoder and row connections, and next up is routing the columns on the back side of the PCB.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-234829.png" alt="Journal Entry 8a" width="500">
>
<br>

>**19 December 2026** <br>
>**Journal 9** <br>
>**~2h 30m** <br><br>
>I finished routing both sides of the PCB, including the rotary encoder. As I went, it got easier to see how the traces on the board matched the schematic. I had to make the board a bit bigger, move the Pico, and change a few pins to get the routes to fit. I also downloaded some 3D models from GrabCAD and assigned them by hand since they weren't in the KiCad library.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-234853.png" alt="Journal Entry 9a" width="500">
>
<br>

>**20 December 2026** <br>
>**Journal 10** <br>
>**~1h 20m** <br><br>
>I moved the Pico up a little to give the keys more room, then ran the DRC and fixed all the critical errors. The connections look good now, with just a few small warnings like silkscreen near the board edge. I checked the 3D fit with one model and the clearance looked fine. Then I exported the Gerber and drill files and zipped them up for fabrication.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-234945.png" alt="Journal Entry 10a" width="500">
>
<br>

>**20 December 2026** <br>
>**Journal 11** <br>
>**~1h 20m** <br><br>
> Started designing the case today, though I hit a few snags along the way. After extruding the bottom plate and modeling the lower housing, I realized I wasn't sure where to position the switch plate. Checking the assembly, I noticed the switch stabs in my imported STEP file were sitting at the wrong height—so I went back into the footprint editor to adjust their vertical/horizontal alignment before moving forward. And then exported and imported back in Onshape.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-25-235404.png" alt="Journal Entry 11a" width="500">
>
<br>

>**20 December 2026** <br>
>**Journal 12** <br>
>**~1h 20m** <br><br>
> Importing the sketch into Onshape gave me a massive headache trying to drag and drop or transform the sketch to line up with the PCB switches kept warping the geometry. I ended up having to extrude it into a 3D part first and align it using mate connectors. Finding a good reference point took forever, so I just snapped it to a corner. Either way, it worked.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-010012.png" alt="Journal Entry 12a" width="500">
>
<br>

>**21 December 2026** <br>
>**Journal 13** <br>
>**~3h** <br><br>
> Next up polish it and assign keycaps to each switch. I’m importing keycaps from GrabCAD to use as a spatial reference before I start modeling. Placing each keycap one by one is a grind! Thus, I first separated and named each of those for better identification while manually placing each keycap. Once done, I also increased its transparency to make it look like polycarbonate keycaps.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-010405.png" alt="Journal Entry 13a" width="500">
>
<br>

>**21 December 2026** <br>
>**Journal 14** <br>
>**~45m** <br><br>
>I cleaned up the enclosure a bit by rounding off the sharp edges. I also didn't add a volume knob to the rotary encoder so I could get a better understanding of the acrylic sheet idea.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-010708.png" alt="Journal Entry 14a" width="500">
>
<br>

>**22 December 2026** <br>
>**Journal 15** <br>
>**~1h 30m** <br><br>
> Split the keyboard into two halves to fit smaller print beds. Added an interlocking joint to reinforce the switch plate, which was previously too thin to support a standard seam. Along with it I alos made some micro stands to join along the top edge at the top of backside of the tray. CAD models of the enclosure are finally all set, exported as .step.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-010917.png" alt="Journal Entry 15a" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-011027.png" alt="Journal Entry 15b" width="500">
>
<br>

>**22 December 2026** <br>
>**Journal 16** <br>
>**~2h** <br><br>
> I started putting together the BOM today. Revising each of the component finding the best price was all ok but took a bit long. While finding the switches and keycaps was a pure headache and all on a thread thin trust of doubtful stores. Wrapped up the bill of materials after diving deep into keycaps, stabilizers, and switches.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-011251.png" alt="Journal Entry 16a" width="500">
>
<br>

>**23 December 2026** <br>
>**Journal 17** <br>
>**~4h 30m** <br><br>
> My lappy doesn't have good rendering capabilities nor I had so much time, thus decided to use a rendering service. I just set all the camera and perfect lighting in blender and just running a one cycle sample to see if all is good. I used step importer and .pcb3d importer extensions. I had to make 3 .blend setups which took very long, given that I don't know anything about blender and obv a very wierd navigation style. To make it look even more photorealistic I assigned and tweaked materials for many elements which took a bit of much time but the results are equally impressive. Once done with, I exported the 3 .blend files and headed to Fox Renderfarm but what I found was for the given blender version the two plugins were unavailable in Fox Renderfarm so I reached out to the support team had a long talk and finally it made those extensions available for everybody. Imprted the .blend files in renderfarm and got cool renders without any system constraints. Huge thanks to Fox Renderfarm support team. Took long but helped many rather than just mobing on another rendering service since the two plugins are very important and Fox renderfarm is just awesome. Felt like a good onetime effort.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-011643.png" alt="Journal Entry 17a" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-011719.png" alt="Journal Entry 17b" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-011829.png" alt="Journal Entry 17c" width="500">
>
><img src="Assets/Keeb_PCB_Render.png" alt="Journal Entry 17d" width="500">
>
><img src="Assets/Keeb_Overall_With_Stand.png" alt="Journal Entry 17e" width="500">
>
><img src="Assets/Keeb_Overall_Render.png" alt="Journal Entry 17f" width="500">
>
<br>

>**24 December 2026** <br>
>**Journal 18** <br>
>**~4h** <br><br>
> Today, I spent time researching and writing a very simple and easily modifiable firmware with just a clean single main.py. Also, learned about flashing and installing on the raspi pico.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-011914.png" alt="Journal Entry 18a" width="500">
>
<br>

>**25 December 2026** <br>
>**Journal 19** <br>
>**~2h 20m** <br><br>
> Once a bit of checking and debugging, the firmware was finally done. Now, since I am planning to use transparent, blank keycaps I decided to make some sticker for the designated keys. I used canva to make cool sheet which can be printed and cut to make each keys' sticker. Estimating a perfect height and width on a landscape A4 size was very difficult of how it would fit on each key's surface. I used a ransomizing art to get the sticker face for each of letters and for the key other than the 26 letter keys I made it from scratch using basic Canva text and elements.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-012040.png" alt="Journal Entry 19a" width="500">
>
<br>

>**25 December 2026** <br>
>**Journal 20** <br>
>**~2h 45m** <br><br>
> Project seems, to be completed. Yayyy! All set now I have uploaded all the files and folders in the repo and pushed it. Organised the repo and wrote a very detailed README.md covering all the required points and stuff.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-26-012154.png" alt="Journal Entry 20a" width="250">
>
<br>

>**Summary:**<br>
> Worked for about 40h 40m in total over two weeks. Was a very interesting journey. I am happy the most of such a cool polished keyboard and a good rendering setup for future projects :D