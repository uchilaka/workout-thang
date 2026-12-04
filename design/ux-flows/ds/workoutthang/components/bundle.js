/* @ds-bundle: {"format":4,"namespace":"WorkoutThang","components":[{"name":"Button"},{"name":"ProgressBar"},{"name":"SetRow"},{"name":"StreakCard"}]} */
(function(){
var h=window.React.createElement;
function Button(p){var v=p.variant||'primary';var c='wt-btn'+(v==='primary'?'':' wt-btn--'+v);
return h('button',{className:c,type:p.type||'button',disabled:p.disabled,onClick:p.onClick},p.children);}
function ProgressBar(p){var pct=Math.max(0,Math.min(100,Math.round(p.value/p.max*100)));
return h('div',{className:'wt-progress'},h('span',null,p.label+': '+p.value+' of '+p.max),
h('div',{className:'wt-progress__track',role:'progressbar','aria-valuenow':p.value,'aria-valuemin':0,'aria-valuemax':p.max,'aria-label':p.label},
h('div',{className:'wt-progress__fill',style:{width:pct+'%'}})));}
function SetRow(p){return h('div',{className:'wt-set'+(p.done?' wt-set--done':'')},
h('span',{className:'wt-set__n'},'Set '+p.number),
h('span',{className:'wt-set__vals'},(p.weight==null||p.unit==='bodyweight')?p.reps+' reps':p.weight+' '+(p.unit||'lb')+' × '+p.reps),
h('button',{className:'wt-set__check',type:'button',onClick:p.onToggle,'aria-pressed':!!p.done,'aria-label':p.done?'Set '+p.number+' done':'Mark set '+p.number+' done'},p.done?'✓':''));}
function StreakCard(p){return h('div',{className:'wt-streak'},h('span',{className:'wt-streak__n'},p.days),
h('div',null,h('div',{className:'wt-streak__l'},'day streak'),h('div',null,p.message||'Nice work. Keep it rolling.')));}
window.WorkoutThang={Button:Button,ProgressBar:ProgressBar,SetRow:SetRow,StreakCard:StreakCard};
})();
