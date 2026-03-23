// 全局变量
let currentUser = '{{ username }}'; // 从模板引擎获取的用户名
let currentPage = 'home';
let pagesLoaded = {
    home: true,
    search: false,
    score: false,
    favorites: false,
    profile: false
};

// 切换页面
function switchPage(pageId) {
    // 更新导航栏选中状态
    document.querySelectorAll('.menu-item').forEach(item => {
        item.classList.remove('active');
    });
    event.currentTarget.classList.add('active');

    // 隐藏所有页面
    document.querySelectorAll('.page-container').forEach(page => {
        page.classList.remove('active');
    });

    // 显示当前页面
    document.getElementById(pageId).classList.add('active');
    currentPage = pageId;

    // 加载页面内容（如果尚未加载）
    if (!pagesLoaded[pageId]) {
        loadPageContent(pageId);
        pagesLoaded[pageId] = true;
    }
}

// 加载页面内容
function loadPageContent(pageId) {
    const pageContainer = document.getElementById(pageId);

    switch(pageId) {
        case 'search':
            loadSearchPage(pageContainer);
            break;
        case 'score':
            loadScorePage(pageContainer);
            break;
        case 'favorites':
            loadFavoritesPage(pageContainer);
            break;
        case 'profile':
            loadProfilePage(pageContainer);
            break;
    }
}

// 加载搜索页内容
function loadSearchPage(container) {
    container.innerHTML = `
        <div class="search-container">
            <div class="search-bar">
                <select id="location-select">
                    <option value="">全部地区</option>
                    <option value="北京">北京</option>
                    <option value="上海">上海</option>
                    <option value="广州">广州</option>
                    <option value="深圳">深圳</option>
                    <!-- 更多选项... -->
                </select>
                <select id="price-range">
                    <option value="">全部价格</option>
                    <option value="0-500">0-500元</option>
                    <option value="501-2000">501-2000元</option>
                    <option value="2001-5000">2001-5000元</option>
                    <option value="5001+">5000元以上</option>
                </select>
                <select id="tour-type">
                    <option value="">全部类型</option>
                    <option value="跟团游">跟团游</option>
                    <option value="自由行">自由行</option>
                    <option value="一日游">一日游</option>
                </select>
                <button onclick="searchProducts()">搜索</button>
            </div>
        </div>
        <div class="product-list">
            <h2>搜索结果</h2>
            <div id="search-results"></div>
        </div>
    `;
}

// 搜索产品
function searchProducts() {
    const params = {
        area: document.getElementById('location-select').value,
        price_range: document.getElementById('price-range').value,
        product_type: document.getElementById('tour-type').value
    };

    axios.get('/api/search', { params })
        .then(response => {
            displaySearchResults(response.data);
        })
        .catch(error => {
            console.error('搜索失败:', error);
            document.getElementById('search-results').innerHTML = '<p>搜索失败，请稍后再试</p>';
        });
}

// 显示搜索结果
function displaySearchResults(products) {
    const container = document.getElementById('search-results');

    if (products.length === 0) {
        container.innerHTML = '<p>没有找到符合条件的旅游产品</p>';
        return;
    }

    container.innerHTML = products.map(product => `
        <div class="product-card">
            <div class="product-info">
                <h4>${product.name} (${product.area})</h4>
                <p>价格: ${product.price}元 | 类型: ${product.type} | 评分: ${product.rating}</p>
                <p>${product.description}</p>
            </div>
            <div class="product-actions">
                <button class="favorite-btn" onclick="toggleFavorite(${product.id}, this)">★</button>
            </div>
        </div>
    `).join('');
}

// 加载评分分析页内容
function loadScorePage(container) {
    container.innerHTML = `
        <div class="chart-container">
            <h3 class="chart-title">用户评分分布</h3>
            <div id="score-chart" style="width: 100%; height: 400px;"></div>
        </div>
        <div class="chart-container">
            <h3 class="chart-title">评分与价格关系</h3>
            <div id="price-score-chart" style="width: 100%; height: 400px;"></div>
        </div>
    `;

    // 初始化评分图表
    initScoreCharts();
}

// 初始化评分图表
function initScoreCharts() {
    // 获取评分数据
    axios.get('/api/score-data')
        .then(response => {
            const scoreChart = echarts.init(document.getElementById('score-chart'));
            scoreChart.setOption({
                tooltip: {
                    trigger: 'item'
                },
                series: [{
                    name: '评分分布',
                    type: 'pie',
                    radius: '70%',
                    data: [
                        { value: response.data.five_star, name: '5星' },
                        { value: response.data.four_star, name: '4星' },
                        { value: response.data.three_star, name: '3星' },
                        { value: response.data.two_star, name: '2星' },
                        { value: response.data.one_star, name: '1星' }
                    ],
                    emphasis: {
                        itemStyle: {
                            shadowBlur: 10,
                            shadowOffsetX: 0,
                            shadowColor: 'rgba(0, 0, 0, 0.5)'
                        }
                    }
                }]
            });

            const priceScoreChart = echarts.init(document.getElementById('price-score-chart'));
            priceScoreChart.setOption({
                tooltip: {
                    trigger: 'axis',
                    axisPointer: {
                        type: 'cross'
                    }
                },
                xAxis: {
                    type: 'category',
                    data: response.data.price_ranges
                },
                yAxis: {
                    type: 'value',
                    name: '平均评分'
                },
                series: [{
                    data: response.data.average_scores,
                    type: 'line',
                    smooth: true,
                    lineStyle: {
                        width: 3,
                        color: '#1E90FF'
                    }
                }]
            });
        })
        .catch(error => {
            console.error('加载评分数据失败:', error);
        });
}

// 加载收藏页内容
function loadFavoritesPage(container) {
    container.innerHTML = `
        <div class="product-list">
            <h2>我的收藏</h2>
            <div id="favorites-list"></div>
        </div>
    `;

    loadFavorites();
}

// 加载收藏数据
function loadFavorites() {
    axios.get('/api/favorites')
        .then(response => {
            const container = document.getElementById('favorites-list');

            if (response.data.length === 0) {
                container.innerHTML = '<p>您还没有收藏任何旅游产品</p>';
                return;
            }

            container.innerHTML = response.data.map(product => `
                <div class="product-card">
                    <div class="product-info">
                        <h4>${product.name} (${product.area})</h4>
                        <p>价格: ${product.price}元 | 类型: ${product.type} | 评分: ${product.rating}</p>
                        <p>${product.description}</p>
                    </div>
                    <div class="product-actions">
                        <button class="favorite-btn favorited" onclick="toggleFavorite(${product.id}, this)">★</button>
                    </div>
                </div>
            `).join('');
        })
        .catch(error => {
            console.error('加载收藏失败:', error);
            document.getElementById('favorites-list').innerHTML = '<p>加载收藏失败，请稍后再试</p>';
        });
}

// 切换收藏状态
function toggleFavorite(productId, element) {
    const isFavorite = !element.classList.contains('favorited');

    axios.post('/api/toggle-favorite', {
        product_id: productId,
        is_favorite: isFavorite
    })
    .then(() => {
        element.classList.toggle('favorited');
        if (currentPage === 'favorites') {
            loadFavorites(); // 如果是收藏页面，刷新列表
        }
    })
    .catch(error => {
        console.error('更新收藏状态失败:', error);
        alert('操作失败，请稍后再试');
    });
}

// 加载个人中心内容
function loadProfilePage(container) {
    container.innerHTML = `
        <div class="profile-container">
            <h2>个人中心</h2>
            <div class="profile-info">
                <p><strong>用户名:</strong> ${currentUser}</p>
                <p><strong>注册时间:</strong> <span id="register-time">加载中...</span></p>
                <p><strong>上次登录:</strong> <span id="last-login">加载中...</span></p>
            </div>
            <button class="logout-btn" onclick="logout()">退出登录</button>
        </div>
    `;

    loadProfileData();
}

// 加载个人资料数据
function loadProfileData() {
    axios.get('/api/profile')
        .then(response => {
            document.getElementById('register-time').textContent = response.data.register_time;
            document.getElementById('last-login').textContent = response.data.last_login;
        })
        .catch(error => {
            console.error('加载个人资料失败:', error);
            document.getElementById('register-time').textContent = '加载失败';
            document.getElementById('last-login').textContent = '加载失败';
        });
}

// 退出登录
function logout() {
    axios.post('/api/logout')
        .then(() => {
            window.location.href = '/login';
        })
        .catch(error => {
            console.error('退出登录失败:', error);
            alert('退出登录失败，请稍后再试');
        });
}

// 初始化首页图表
function initHomeCharts() {
    // 获取首页数据
    axios.get('/api/home-data')
        .then(response => {
            // 更新统计数据
            document.getElementById('total-products').textContent = `${response.data.total_products} 个`;
            document.getElementById('total-destinations').textContent = `${response.data.destinations} 个`;
            document.getElementById('total-cities').textContent = `${response.data.cities} 个`;

            // 初始化地图
            const mapChart = echarts.init(document.getElementById('china-map'));
            mapChart.setOption({
                title: {
                    text: '旅游产品地域分布',
                    left: 'center'
                },
                tooltip: {
                    trigger: 'item',
                    formatter: '{b}<br/>产品数量: {c}'
                },
                visualMap: {
                    min: 0,
                    max: Math.max(...response.data.map_data.map(item => item.value)),
                    text: ['高', '低'],
                    realtime: false,
                    calculable: true,
                    inRange: {
                        color: ['#50a3ba', '#eac736', '#d94e5d']
                    }
                },
                series: [{
                    name: '产品数量',
                    type: 'map',
                    map: 'china',
                    roam: true,
                    emphasis: {
                        label: {
                            show: true
                        }
                    },
                    data: response.data.map_data
                }]
            });

            // 初始化品牌图表
            const brandChart = echarts.init(document.getElementById('brand-chart'));
            brandChart.setOption({
                tooltip: {
                    trigger: 'axis',
                    axisPointer: {
                        type: 'shadow'
                    }
                },
                xAxis: {
                    type: 'category',
                    data: response.data.brands.map(item => item.name)
                },
                yAxis: {
                    type: 'value'
                },
                series: [{
                    data: response.data.brands.map(item => item.count),
                    type: 'bar',
                    showBackground: true,
                    itemStyle: {
                        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                            { offset: 0, color: '#83bff6' },
                            { offset: 0.5, color: '#188df0' },
                            { offset: 1, color: '#1E90FF' }
                        ])
                    }
                }]
            });

            // 初始化类型图表
            const typeChart = echarts.init(document.getElementById('type-chart'));
            typeChart.setOption({
                tooltip: {
                    trigger: 'item'
                },
                legend: {
                    orient: 'vertical',
                    left: 'left'
                },
                series: [{
                    name: '旅游类型',
                    type: 'pie',
                    radius: '50%',
                    data: response.data.types.map(item => ({
                        value: item.count,
                        name: item.name
                    })),
                    emphasis: {
                        itemStyle: {
                            shadowBlur: 10,
                            shadowOffsetX: 0,
                            shadowColor: 'rgba(0, 0, 0, 0.5)'
                        }
                    }
                }]
            });

            // 窗口大小变化时重绘图表
            window.addEventListener('resize', function() {
                mapChart.resize();
                brandChart.resize();
                typeChart.resize();
            });
        })
        .catch(error => {
            console.error('加载首页数据失败:', error);
        });
}

// 页面加载时初始化
window.onload = function() {
    initHomeCharts();
};