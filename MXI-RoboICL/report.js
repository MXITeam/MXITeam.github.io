const image = document.querySelector('#current-wrist');
const frameButtons = [...document.querySelectorAll('[data-frame]')];
const caption = document.querySelector('#wrist-caption');
const poses = document.querySelector('#wrist-poses');
let current = 'approach';
let frames;
function showPoses() {
  if (!frames) return;
  poses.replaceChildren(...['expert', current].map(key => {
    const frame = frames[key];
    const block = document.createElement('pre');
    const matrix = frame.pose.map(row => row.map(v => v.toFixed(4).padStart(8)).join(' ')).join('\n');
    block.textContent = (key === 'expert' ? 'Expert' : 'Current') + ' · ' + frame.side + ' wrist · step ' + frame.step + '\n' + matrix;
    return block;
  }));
}
const study = document.querySelector('.observation-study');
const cueButtons = [...study.querySelectorAll('button[data-wrist-cue]')];
const cueCopy = {
  center: ['Projected grasp center', 'The red cross marks the nominal grasp center in each view.'],
  pads: ['Inner finger-pad edges', 'The cyan lines trace the inner edges of the pads. They move closer together as the gripper closes.'],
  target: ['Pen outline', 'Compare the outline of the purple pen with the opening between the pads.']
};
function showAnnotations() {
  if (!frames) return;
  for (const [slot,key] of [['expert','expert'],['current',current]]) {
    const frame = frames[key], [u,v] = frame.uv;
    const edges = frame.padEdges.map(edge => 'M'+edge[0].join(' ')+' L'+edge[1].join(' ')).join(' ');
    const target = frame.readerTargetOutline.map(p=>p.join(',')).join(' ');
    study.querySelector('[data-wrist-annotation="'+slot+'"]').innerHTML =
      '<g data-cue="center"><circle class="center-halo" cx="'+u+'" cy="'+v+'" r="26"/><circle class="center-ring" cx="'+u+'" cy="'+v+'" r="21"/></g>'+
      '<g data-cue="pads"><path class="pad-halo" d="'+edges+'"/><path class="pad-emphasis" d="'+edges+'"/></g>'+
      '<g data-cue="target"><polygon points="'+target+'"/></g>';
  }
}
cueButtons.forEach(button=>button.addEventListener('click',()=>{
  const cue=button.dataset.wristCue;
  study.dataset.wristCue=cue;
  cueButtons.forEach(item=>item.setAttribute('aria-pressed',String(item===button)));
  study.querySelectorAll('.wrist-feature-label').forEach(label=>label.textContent=cueCopy[cue][0]);
  study.querySelector('[data-wrist-cue-note]').textContent=cueCopy[cue][1];
}));
frameButtons.forEach(button => button.addEventListener('click', () => {
  current = button.dataset.frame;
  const held = current === 'hold';
  image.src = '../assets/observations/' + current + '.webp';
  image.alt = held ? 'Purple pen between the left finger pads at step 266' : 'Purple pen to the right of the left grasp center at step 87';
  document.querySelector('#live-camera').textContent = 'Left wrist · step ' + (held ? 266 : 87);
  caption.textContent = held ? 'By step 266, the robot holds the pen between the pads of its left gripper.' : 'At step 87, the pen lies to the right of the cross in the robot’s left wrist view.';
  frameButtons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  showPoses();showAnnotations();
}));
Promise.all([
  fetch('../assets/observations/frames.json').then(r=>r.json()),
  fetch('../assets/observations/wrist-highlights.json').then(r=>r.json())
]).then(([data,highlights])=>{
  frames=Object.fromEntries(Object.entries(data).map(([key,frame])=>[key,{...frame,...highlights[key]}]));
  showPoses();showAnnotations();
}).catch(()=>{poses.textContent='Pose data could not be loaded.';});
const detailButton = document.querySelector('#crop-mode');
detailButton.addEventListener('click', () => {
  const enabled = document.querySelector('.observation-pair').toggleAttribute('data-detail');
  detailButton.setAttribute('aria-pressed', String(enabled));
});

// Reveal a cited paper (or supplementary analysis) before navigating to its anchor.
function revealAnchor(hash) {
  const target = document.getElementById(hash.slice(1));
  if (!target) return;
  for (let parent = target; parent; parent = parent.parentElement) {
    if (parent.tagName === 'DETAILS') parent.open = true;
  }
  return target;
}
document.addEventListener('click', event => {
  const link = event.target.closest('a[href^="#"]');
  if (link) revealAnchor(link.hash);
});
function revealHash() {
  const target = revealAnchor(location.hash);
  if (target) requestAnimationFrame(() => target.scrollIntoView({block:'start'}));
}
addEventListener('hashchange', revealHash);
if (location.hash) revealHash();
