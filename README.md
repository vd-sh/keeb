# keeb
Custom 65% mechanical keyboard.

## About
Keeb is a 65% mechanical keyboard featuring a Raspberry Pi Pico, Cherry MX switches, an EC11 rotary encoder, a custom PCB, and an enclosure with transparent polycarbonate keycaps and acrylic sheet covers. Keeb is a non-ortholinear/row-staggered standard keyboard built from scratch using Onshape, VS Code, KiCad, and Canva. It features a very cool look when combined with custom stickers on transparent polycarbonate keycaps and an open-style acrylic cover over the Pico and rotary encoder (not illustrated in images or renders, to be made at the time of build). It also features an optional [Keeb Stand](https://github.com/vd-sh/keeb-stand) made as a previous project, which can be printed along with the enclosure.

## Project Glimpse
1. PCB schematic in KiCad

    <img src="Assets/Screenshot-2026-12-22-002038.png" alt="PCB schematic in KiCad" width="550">
    <br><br>

2. PCB layout in KiCad

    <img src="Assets/Screenshot-2026-12-22-002133.png" alt="PCB layout in KiCad" width="550">
    <br><br>

3. 3D view of PCB in KiCad

    <img src="Assets/Screenshot-2026-12-22-002712.png" alt="3D view of PCB in KiCad" width="550">
    <br><br>

4. 3D view of ray-traced PCB in KiCad

    <img src="Assets/Screenshot-2026-12-22-002808.png" alt="3D view of ray-traced PCB in KiCad" width="550">
    <br><br>

5. Keeb enclosure in Onshape (Front)

    <img src="Assets/Screenshot-2026-12-22-003127.png" alt="Keeb enclosure in Onshape (Front)" width="550">
    <br><br>

6. Keeb enclosure in Onshape (Back)

    <img src="Assets/Screenshot-2026-12-22-003208.png" alt="Keeb enclosure in Onshape (Back)" width="550">
    <br><br>

7. Keeb overall in Onshape (Front)

    <img src="Assets/Screenshot-2026-12-22-004549.png" alt="Keeb overall in Onshape (Front)" width="550">
    <br><br>

8. Keeb overall in Onshape (Back)

    <img src="Assets/Screenshot-2026-12-22-004625.png" alt="Keeb overall in Onshape (Back)" width="550">
    <br><br>

9. Keeb with stand overall in Onshape (Front)

    <img src="Assets/Screenshot-2026-12-22-004653.png" alt="Keeb with stand overall in Onshape (Front)" width="550">
    <br><br>

10. Keeb with stand overall in Onshape (Back)

    <img src="Assets/Screenshot-2026-12-22-004724.png" alt="Keeb with stand overall in Onshape (Back)" width="550">
    <br><br>

11. Keeb stand in Onshape

    <img src="Assets/Screenshot-2026-12-22-003725.png" alt="Keeb stand in Onshape" width="550">
    <br><br>

12. Firmware in Code

    <img src="Assets/Screenshot-2026-12-22-005353.png" alt="Firmware in Code" width="550">
    <br><br>

13. Blender-rendered image of the PCB

    <img src="Assets/Keeb_PCB_Render.png" alt="Blender rendered image of the PCB" width="550">
    <br><br>

14. Blender-rendered image of Keeb

    <img src="Assets/Keeb_Overall_Render.png" alt="Blender rendered image of Keeb" width="550">
    <br><br>

15. Blender-rendered image of Keeb with stand

    <img src="Assets/Keeb_Overall_With_Stand.png" alt="Blender rendered image of Keeb with stand" width="550">
    <br><br>

16. Sticker Sheet

    <img src="Art/Keeb-Sticker-Sheet.png" alt="Sticker Sheet" width="550">
    <br><br>

## Repository Structure
```text
keeb/
├── Art/
├── Assets/
├── Firmware/
├── Hardware/
│   ├── CAD/
|   |   ├── Collective/
|   |   ├── Enclosure/
|   |   └── Stand/
│   └── PCB/
│       ├── 3D-Models/
│       └── Fabrication/
├── BOM.csv
├── JOURNAL.md
├── LICENSE
└── README.md
```
- Art/ includes sticker files for the keyboard, and Assets/ has project images
- Firmware/ has all the necessary firmware to flash your Keeb Raspberry Pi Pico with.
- Hardware/CAD/Collective/ has .step files of the overall Keeb design (With and without a stand) along with some additional 3d models used (Keycaps).
- Hardware/CAD/Enclosure/ serves the .step files for the enclosure along with the assembly.
- Hardware/CAD/Stand has .step files of the Keeb Stand.
- Hardware/PCB/ includes .kicad files which can be used to directly modify the PCB and schematic in KiCad.
- Hardware/PCB/3D-Models/ has all the additional 3d models attached with footprints of PCB components.
- Hardware/PCB/Fabrication/ includes all the files required to get the Keeb PCB fabricated. (Recommended to print only the bare board and hand-solder the components)

## View live in Onshape
1. To view the Keeb enclosure in Onshape, click [here!](https://cad.onshape.com/documents/9849cbe29fe5fde7c7d5a94d/w/0e0cc104b7d59ef96fb02b27/e/3e0cffcea6ff69688ad7d428)
2. To view Keeb overall in Onshape, click [here!](https://cad.onshape.com/documents/14c52bef5392481dba913bed/w/6ad6bcc389c2b7182bfd6ae8/e/18702b10a4be78a35e7f09ec)
3. To view the Keeb stand in Onshape, click [here!](https://cad.onshape.com/documents/958384e744093b0ab69d41c5/w/87040f7a5fc41575464cf7d8/e/b2adbc03bb053c831695fbe7)

## How to get your own Keeb?
1. Download the following (.step) files:
    - [Keeb-Enclosure-Left.step](Hardware/CAD/Enclosure/Keeb-Enclosure-Left.step)
    - [Keeb-Enclosure-Right.step](Hardware/CAD/Enclosure/Keeb-Enclosure-Right.step)
    - [Keeb-Enclosure-Supports.step](Hardware/CAD/Enclosure/Keeb-Enclosure-Supports.step)
    - [Keeb-Stand-Left.step](Hardware/CAD/Stand/Keeb-Stand-Left.step)
    - [Keeb-Stand-Right.step](Hardware/CAD/Stand/Keeb-Stand-Right.step)
2. Head to your 3D printing service and get a print with the specs mentioned further below in the README.
3. Download the KiCAD PCB project files i.e. [.kicad_sch](Hardware/PCB/Keeb.kicad_sch), [.kicad_pcb](Hardware/PCB/Keeb.kicad_pcb) and [.kicad_pro](Hardware/PCB/Keeb.kicad_pro)
4. Import these files into KiCad and edit them as you want!
5. Export the fabrication files required by your fabrication service. This may include gerber.zip, pick_and_place.csv, bom.csv, etc. Make sure there are no DRC errors while exporting.
6. Upload the gerber.zip as well as the fabrication files to your fabricator's service and use the specifications mentioned below. Fabricator recommended: [JLCPCB](https://jlcpcb.com).
7. Order the components and other required materials mentioned in [bill of materials](BOM.csv).
8. After you get your components, solder them on your PCB!
9. Use a multimeter to check the functioning of the components. Ensure the correct direction of diodes while soldering.
10. Download [Firmware](Firmware/main.py).
11. Follow the steps below to complete setting up the firmware:

    ---

    **1. Download CircuitPython**<br>
    1. Go to [https://circuitpython.org/downloads](https://circuitpython.org/downloads) and search for your board (**Raspberry Pi Pico**, or **Raspberry Pi Pico W** if yours has Wi-Fi).
    2. Download the latest **9.x** `.uf2` file.

    ---

    **2. Put the Pico in bootloader mode**<br>
    1. Unplug the Pico from USB.
    2. Hold down the **BOOTSEL** button on the Pico.
    3. While holding it, plug the Pico into your PC, then let go of the button.
    4. A drive called `RPI-RP2` will show up on your PC.

    ---

    **3. Install CircuitPython**<br>
    Drag the `.uf2` file you downloaded onto the `RPI-RP2` drive. The drive will disappear and the Pico will restart. A new drive called `CIRCUITPY` will appear. This is normal.<br>

    ---

    **4. Copy the firmware**<br>
    1. Open the `CIRCUITPY` drive.
    2. If you see a file called `code.py`, **delete it**. It runs before `main.py`, so your keyboard code would never start.
    3. Copy `Firmware/main.py` from this repo into the top folder of `CIRCUITPY`.

    No extra libraries are needed. `main.py` is the only file you have to add.<br>

    ---

    **5. Done**<br>
    The Pico restarts by itself once the file finishes copying, and the keyboard works right away. It starts automatically every time you plug it in. To test it, type a few keys, hold `fn` and press a number key for F-keys, and turn the knob for volume.<br>
    If the knob changes the volume in the wrong direction, open `main.py` on the `CIRCUITPY` drive and swap `board.GP18` and `board.GP17` in main.py rotary.<br>
    If nothing happens, connect to the Pico's serial console (for example with the free Thonny or Mu editor) to see any error message.

    ---

12. Once done with the firmware, join the left and right parts of the enclosure using the two connectors and light super glue. Then paste the small supports at the bottom of the enclosure. Let it settle for some time.
13. Once done, cut a small length of duct tape and paste it on the upper side of the joint of the left and right parts of the enclosure. This will make the joint more firm.
14. Now, place the PCB in the enclosure and stick it using superglue. Before doing so, ensure everything is soldered properly.
15. 
    - Now cut an acrylic sheet with dimensions large enough to cover the pico and the encoder. 
    - Make small fillets around the acrylic (Optional; this will look good). Now make 4 holes for the M2 screw in the 4 corners of it and one opening hole for the rotary (ensure it fits in properly).
    - Put the screws in the acrylic sheet corners and stick with superglue.
    - Further, place it over the pico, encoder, and STICK the other end of the screws onto the PCB. This will make a good-looking guard for the components.

> [!NOTE]
> The above steps may be difficult to follow with guidelines only and no illustrative image. One may skip this while making. Images will be added soon :D

16. Put in the transparent, blank keycaps according to the row number and sizes. Make sure to put in the O-rings! Moreover, the required keycap sizes are:

    | **Row** | **1u Keys** | **Larger Keys (Count × Size)** | **Larger Key Positions** | **Row Keys** | **Row Width** |
    |---|---|---|---|---|---|
    | **Row 1** *(Number Row)* | 14 | **1× 2u** | Backspace | 15 | 16u |
    | **Row 2** *(QWERTY)* | 13 | **2× 1.5u** | Tab, Backslash (`\`) | 15 | 16u |
    | **Row 3** *(ASDF)* | 12 | **1× 1.75u**, **1× 2.25u** | Caps Lock (1.75u), Enter (2.25u) | 14 | 16u |
    | **Row 4** *(ZXCV)* | 12 | **2× 2u** | Left Shift (2u), Right Shift (2u) | 14 | 16u |
    | **Row 5** *(Spacebar Row)* | 7 | **1× 1.25u**, **1× 1.5u**, **1× 6.25u** | Bottom modifiers (1.25u, 1.5u), Spacebar (6.25u) | 10 | 16u |
    | **Total** | **58** | **10 larger keys** | **1× 1.25u, 3× 1.5u, 1× 1.75u, 3× 2u, 1× 2.25u, 1× 6.25u** | **68** | **80u** |

17. Get the stickers printed and paste them on the keycaps with the specs mentioned below. And if you would love to have a matching stand for keeb, get it printed right away!
18. Go make typos!

## Fabrication Specs
1. 3D Print:
    - Printer: 0.2mm Standard Quality
    - Material: PLA
    - Color: Orange & White (Or as you wish!)
    - Infill: 30%

2. PCB:
    - Layers: 2 Layers
    - Base material: FR4
    - Board Thickness: 1.6mm
    - Solder Mask Color: White (Or choose as you wish)
    - Silkscreen Color: Black (Or any that contrasts well with the solder mask color)
    - Finish: HASL (With lead)
    - Via Covering: Untented

3. Sticker Sheet:
    - Color: CMYK
    - Sheet: Landscape (A4)

## [BOM](BOM.csv) as a table
| Sr. No. | Item                                           | Quantity      | Price (USD) | Total Price (USD) | Link                                                                                  |
|---------|------------------------------------------------|---------------|-------------|-------------------|---------------------------------------------------------------------------------------|
| 1       | Raspberry Pi Pico (With Headers)               | 1             | 6           | 6                 | https://robu.in/product/raspberry-pi-pico-with-headers/                               |
| 2       | EC11 Rotary Encoder                            | 1             | 3           | 3                 | https://amzn.in/d/06KdYBKE                                                            |
| 3       | 1N4148 Diode 200mA 100V DO-35 (DO-204AH)       | 1 Pack (~100) | 2           | 2                 | https://amzn.in/d/0eKj9qIp                                                            |
| 4       | Rotary Encoder Knob                            | 1             | 2           | 2                 | https://amzn.in/d/0dC8fMZK                                                            |
| 5       | Custom PCB                                     | 5 (MOQ)       | 4.3         | 21.5              | https://jlcpcb.com                                                                    |
| 6       | Custom 3D Printed Enclosure (PLA ~170gm)             | 1             | 6.5         | 6.5               | https://robu.in                                                                       |
| 7       | Custom 3D Printed Keeb Stand (PLA ~100gm) (Optional) | 1             | 5           | 5                 | https://robu.in                                                                       |
| 8       | Cherry MX Red Switch                           | 8 Pack (>68)  | 4           | 32                | https://mkys.cc/4Eagh8                                                                |
| 9       | Transparent Keycap Set                         | 1             | 16.5        | 16.5              | https://curiositycaps.in/products/crystal-transparent-english-japanese-cherry-keycaps |
| 10      | MX Stabilizer 4x 2U and 1x 6.25U               | 1 Pack        | 6           | 6                 | https://amzn.in/d/0djVl2fJ                                                            |
| 11      | Superglue                                      | 1             | 3           | 3                 | https://amzn.in/d/0aTm65Rt                                                            |
| 12      | M2 x 20mm Screw (Optional)                     | 1 Pack        | 2.5         | 2.5               | https://amzn.in/d/0hUzn7yb                                                            |
| 13      | Small Acrylic Sheet (Optional)                 | 1             | 2           | 2                 | https://amzn.in/d/0ftDArUu                                                            |
| 14      | Custom Sticker Sheet Print (Optional)          | 10 (MOQ)      | 0.45        | 4.5               | Any local store or https://canva.com                                                  |
| 15      | Solder Kit (Tools)                             | 1             | 4           | 4                 | https://amzn.in/d/04KwY3st                                                            |
| 16      | Digital Multimeter (Tools)                     | 1             | 9           | 9                 | https://amzn.in/d/09RPqMMr                                                            |
| 17      | Thin O-Rings (Optional)                        | 1 Pack        | 12          | 12                | https://amzn.in/d/06GBLiGU                                                            |
| 18      | Male Micro USB to Type C Female (Optional)     | 1             | 1           | 1                 | https://amzn.in/d/04QfM6gc                                                            |
| 19      | Duct Tape                                      | 1             | 2           | 2                 | https://amzn.in/d/01lt94Wi                                                            |
|         | Shipping                                       |               |             | 22                |                                                                                       |
|         | Total                                          |               |             | 162.5             |                                                                                       |

## License
[MIT](LICENSE) - Use, modify, share as you like!

## Notes
- If ya'll like this project, make sure to see my other projects [Carbon Deck](https://github.com/vd-sh/carbon-deck), [Tab Mount](https://github.com/vd-sh/tab-mount), or [PiCam2W](https://github.com/vd-sh/picam2w)
- Or simply visit my [profile](https://github.com/vd-sh) to see the latest projects :D
