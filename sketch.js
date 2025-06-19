let bgPicker;
let strokePicker;
let slider;
let slider2;
let button;
let clearBtn;
let symmetry = 6;
let angle;
let strokew = 3;
let pg;

let sliderLabel;
let slider2Label;

function setup() {
  angleMode(DEGREES);
  createCanvas(windowWidth / 2, windowWidth / 2);

  // Create drawing layer
  pg = createGraphics(width, height);
  pg.angleMode(DEGREES);
  pg.translate(0, 0);

  // Save Button
  button = createButton('Save Image');
  button.position(width + 10, 310);
  button.mousePressed(saveDrawing);

  // Clear Button
  clearBtn = createButton('Clear Canvas');
  clearBtn.position(width + 10, 410);
  clearBtn.mousePressed(() => {
    pg.clear(); // only clear the drawing layer
  });

  // Color Pickers
  bgPicker = createColorPicker('black');
  bgPicker.position(width + 10, 100);

  strokePicker = createColorPicker('white');
  strokePicker.position(width + 10, 140);

  // Symmetry slider and label
  sliderLabel = createSpan('Symmetry: ' + symmetry);
  sliderLabel.position(width + 10, 10);

  slider = createSlider(1, 10, symmetry);
  slider.position(width + 110, 10);
  slider.size(100);

  // Stroke weight slider and label
  slider2Label = createSpan('Stroke Weight: ' + strokew);
  slider2Label.position(width + 10, 40);

  slider2 = createSlider(1, 10, strokew);
  slider2.position(width + 130, 40);
  slider2.size(100);

  background(bgPicker.color()); // visible background
}

function saveDrawing() {
  // Merge pg onto a temporary canvas before saving
  let tempCanvas = createGraphics(width, height);
  tempCanvas.background(bgPicker.color());
  tempCanvas.image(pg, 0, 0);
  save(tempCanvas, 'Picture.jpg');
}

function draw() {
  // Update UI values
  symmetry = slider.value();
  strokew = slider2.value();
  sliderLabel.html('Symmetry: ' + symmetry);
  slider2Label.html('Stroke Weight: ' + strokew);
  angle = 360 / symmetry;

  // Set visible background
  background(bgPicker.color());

  // Draw the persistent drawing layer
  image(pg, 0, 0);

  // Only draw if mouse is pressed and inside canvas
  if (mouseX > 0 && mouseX < width && mouseY > 0 && mouseY < height && mouseIsPressed) {
    let x = mouseX - width / 2;
    let y = mouseY - height / 2;
    let px = pmouseX - width / 2;
    let py = pmouseY - height / 2;

    pg.push();
    pg.translate(width / 2, height / 2);
    pg.stroke(strokePicker.color());
    pg.strokeWeight(strokew);

    for (let i = 0; i < symmetry; i++) {
      pg.push();
      pg.rotate(i * angle);
      pg.line(x, y, px, py);
      pg.scale(1, -1);
      pg.line(x, y, px, py);
      pg.pop();
    }

    pg.pop();
  }
}

