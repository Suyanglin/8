// 随机移动图片的JavaScript代码
function moveImageRandomly() {
    var img = document.getElementById('randomImage');
    if (!img) return;
    
    // 获取窗口尺寸
    var maxX = window.innerWidth - img.width - 20;
    var maxY = window.innerHeight - img.height - 20;
    
    // 生成随机位置
    var randomX = Math.floor(Math.random() * maxX);
    var randomY = Math.floor(Math.random() * maxY);
    
    // 设置新位置
    img.style.left = randomX + 'px';
    img.style.top = randomY + 'px';
}

// 页面加载完成后开始移动
window.onload = function() {
    // 初始化图片位置
    moveImageRandomly();
    
    // 每1秒移动一次
    setInterval(moveImageRandomly, 1000);
};
