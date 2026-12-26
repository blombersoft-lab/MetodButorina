const choices = [...document.querySelectorAll('[data-way]')];
const route = document.querySelectorAll('.route p');
const scenarios = [Array.from(route, el=>el.textContent), [
  'По регламенту я могу пользоваться только приложением на часах.',
  'Проверю совместимость часов и доступ к микрофону. На пробном запуске нужно услышать ответ личного помощника прямо на часах.'
]];
choices.forEach((button,i)=>button.onclick=()=>{
  choices.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
  route.forEach((el,k)=>el.textContent=scenarios[i][k]);
});
const rail=[...document.querySelectorAll('.rail a')];
const steps=rail.map(a=>document.querySelector(a.hash));
let last=-1;
function updateStep(){
  const i=Math.max(0,steps.filter(el=>el.getBoundingClientRect().top<innerHeight*.38).length-1);
  if(i===last)return;
  last=i;
  document.querySelector(".mobileStep").textContent="↑ К схеме · "+(i+1)+" / 9 · "+rail[i].textContent;
  rail.forEach((a,n)=>{
    if(i===n)a.setAttribute('aria-current','step');
    else a.removeAttribute('aria-current');
    a.classList.toggle('passed',n<i);
  });
}
addEventListener('scroll',updateStep,{passive:true});
addEventListener('resize',updateStep);
updateStep();
const run=document.querySelector('#run');
const state=document.querySelector('#simstate');
const frames=[
  [state.querySelector('p').textContent,state.querySelector('small').textContent,run.textContent],
  ['Квота исчерпана · Пост № 2 на месте','Проверили папку. Плана ролика нет. В примере есть доступная замена с нужными правами.','Возобновить только ролик'],
  ['Пост № 2 + план ролика № 2','Готовы 2 из 2 материалов. Пост не создавали повторно. Дублей и публикаций нет.','Повторить опыт']
];
let frame=0;
run.onclick=()=>{
  frame=(frame+1)%frames.length;
  const [title,info,action]=frames[frame];
  state.querySelector('p').textContent=title;
  state.querySelector('small').textContent=info;
  run.textContent=action;
  document.getElementById('progress').textContent=title+'. '+info;
};
const fields=['answer','goal','metric','pick','decision'].map(id=>document.getElementById(id));
const goals=[...document.querySelectorAll('.goals button')];
const versions=[fields.map(el=>el.innerHTML),[
  '<b>Вы</b>Я трачу весь вечер на пост и ролик для предпринимателей. Хочу укладываться в полчаса. У меня уже есть голосовые заметки.',
  'Тратить на выпуск не больше 30 минут личного времени.',
  'Замерим время автора от записи заметки до окончания правок. Время ожидания ответа ИИ учтём отдельно.',
  'Начну с шаблона и папки черновиков. Дам автору оба текста на одну совместную проверку, чтобы не согласовывать их по очереди.',
  'Отметить время, потраченное на запись и правки. Если вышло больше 30 минут, найдём самый долгий шаг и упростим его перед следующим выпуском.'
]];
goals.forEach((b,i)=>b.onclick=()=>{
  goals.forEach(g=>g.setAttribute('aria-pressed',String(b===g)));
  fields.forEach((el,k)=>el.innerHTML=versions[i][k]);
});
