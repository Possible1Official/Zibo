# Zibo <img src="images/bgless_mini-zibo.png" alt="Happy robot" align="absmiddle" height="70" />

I am working on a desktop robot called Zibo. Although I originally thought to keep it specilized for studying, I then realised that there is no reason it should only serve this purpose. Zibo should be able to display emotion on the screen and also physically move its head – this is essentially the key feature for me.

This is Zibo’s CAD drawing with the shell removed to expose internal features.
<img src="images/Capture.PNG">

## How does it work?

Two FEETECH servos are in the head section of Zibo. One controls left-right motion via a belt; and the second allows the screen to be raised/lowered.

On top of the main PCB sits a Raspberry Pi Compute Module 5 which acts as the computer. Below this is a bespoke carrier board for Zibo. This carries the screen, camera, speaker amplifier and four mics along with another Pico computer. The CM5 will control Zibo’s emotion display and companion application. The Pico will manage the motors.

<img src="images/PCB.PNG">

## Where things are

### CAD:

[STEP](cad/Zibo_STEP.step) and [Parasolid](cad/Zibo_Parasolid.x_t) files both contain detailed models of the body, PCB and electronics. The PCB model is for assessment of fit only.
<img src="images/Capture(1).png">
Here is the OnShape link to the document: https://cad.onshape.com/documents/f978c6c8f4b6d86b337e2556/w/15b3bb850eae0cdfcd613dd1/e/d1e3fcdc7d9118df059c9b33

### PCB:

Open the `.eprj3` within [hardware/easyeda](hardware/easyeda/) in EasyEDA Pro. Ensure that the `pcb/` and `sch/` directories are co-located with this file as otherwise the project will not access the true design.
<img src="images/zibo-pcb.png">

### Manufacturing:

Within [hardware/easyeda/manufacturing/](hardware/easyeda/manufacturing/) are the Gerber, drill and assembly data files.

### Firmware:

Within the [Pico](firmware/pico/) and [CM5](firmware/pi/) directories are initial firmware programmes to enable operation of Zibo’s hardware. These have not yet been loaded onto Zibo. Motor enable is disabled by default in the Pico programme and no motor control instructions have currently been included. The CM5 firmware is for evaluating screen and audio functionality only and is not for the complete Zibo application.

## Testing completed so far:

Using MuJoCo, I was been able to turn Zibo 90° left, 90° right and 50° up. I have also tested the 45° up position of the head which luckily didn't hit anything.

---
***A quick note, I haven't attached any other format file for CAD because I am using OnShape and I don't think it has a native file format like F3D(for Fusion).
One more thing, the image at Zibo/images/bgless_mini-zibo.png is just for illustrative purpose and actually it a 3D printed mini keychain version of this original project***
