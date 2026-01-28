function sendCommand(cmd) {
  fetch('/' + cmd, { method: 'POST' });
}

document.addEventListener('keydown', (e) => {
  const k = e.key.toLowerCase();
  if (k === 'w') sendCommand('forward');
  if (k === 's') sendCommand('backward');
  if (k === 'a') sendCommand('left');
  if (k === 'd') sendCommand('right');
  if (k === ' ') sendCommand('stop');

  if (k === 'i') sendCommand('servo_up');
  if (k === 'k') sendCommand('servo_down');
  if (k === 'j') sendCommand('servo_left');
  if (k === 'l') sendCommand('servo_right');
});
