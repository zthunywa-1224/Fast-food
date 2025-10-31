const items = ["apricot","banana","cherry"];
for(let i = items.length-1;
i > 0;i-=1){
console.log('${i}.${items[i]}');
}
x = 0;
i = 0;
do{
x = x + i;
console.log(x);
i++
}
while(i < 5 );
