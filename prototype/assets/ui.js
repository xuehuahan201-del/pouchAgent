/* ============================================================
   钱袋子 Agent · 原型公共层
   - 图标（内联 SVG）
   - 手机 chrome（状态栏 / 底栏 / 悬浮记账键）
   - 管理端 chrome（侧栏 / 顶栏）
   用法：<i data-icon="home" data-size="20"></i>
   ============================================================ */
(function (global) {
  const ICONS = {
    home: '<path d="M3.2 10.4 12 3.4l8.8 7v9.1a1.5 1.5 0 0 1-1.5 1.5h-4.6v-6.2H9.3V21H4.7a1.5 1.5 0 0 1-1.5-1.5z"/>',
    book: '<path d="M5 4.5A1.5 1.5 0 0 1 6.5 3H19v15.5H6.5A1.5 1.5 0 0 0 5 20z"/><path d="M5 20a1.5 1.5 0 0 0 1.5 1.5H19V18.5"/><path d="M9 7.5h6"/>',
    plus: '<path d="M12 5v14M5 12h14"/>',
    chart: '<path d="M4 20V11M9.3 20V5M14.7 20v-6.5M20 20V8"/><path d="M2 20h20" opacity=".35"/>',
    user: '<circle cx="12" cy="8.2" r="3.7"/><path d="M4.6 20.4c.7-3.6 3.7-5.6 7.4-5.6s6.7 2 7.4 5.6"/>',
    bell: '<path d="M18 15.5V10a6 6 0 1 0-12 0v5.5L4.5 18h15z"/><path d="M9.8 21a2.4 2.4 0 0 0 4.4 0"/>',
    settings: '<circle cx="12" cy="12" r="3"/><path d="M19.4 14.5a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.2a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.2a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3H9a1.6 1.6 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.2a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8V9a1.6 1.6 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.2a1.6 1.6 0 0 0-1.4 1z"/>',
    sparkles: '<path d="M12 3.5 13.6 8 18 9.6 13.6 11.2 12 15.7 10.4 11.2 6 9.6 10.4 8z"/><path d="M18.5 15.5 19.2 17.3 21 18l-1.8.7-.7 1.8-.7-1.8L16 18l1.8-.7z"/><path d="M5.5 3 6 4.3 7.3 4.8 6 5.3 5.5 6.6 5 5.3 3.7 4.8 5 4.3z" opacity=".7"/>',
    camera: '<path d="M4 8.5h2.8L8.5 6h7l1.7 2.5H20a1.5 1.5 0 0 1 1.5 1.5v8A1.5 1.5 0 0 1 20 19.5H4A1.5 1.5 0 0 1 2.5 18v-8A1.5 1.5 0 0 1 4 8.5z"/><circle cx="12" cy="14" r="3.4"/>',
    image: '<rect x="3" y="4" width="18" height="16" rx="2.2"/><circle cx="8.5" cy="9.5" r="1.6"/><path d="M4 17.5l4.6-4.6 3.6 3.6 2.6-2.6L20 18"/>',
    upload: '<path d="M12 16V4.5"/><path d="M7.5 9 12 4.5 16.5 9"/><path d="M4 15v3.5A1.5 1.5 0 0 0 5.5 20h13a1.5 1.5 0 0 0 1.5-1.5V15"/>',
    pen: '<path d="M16.5 3.9a2.6 2.6 0 0 1 3.6 3.6L7.6 20H4v-3.6z"/><path d="M14.4 6l3.6 3.6"/>',
    robot: '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 4.4V8"/><circle cx="12" cy="3.4" r="1.2"/><path d="M9 13h.01M15 13h.01"/><path d="M9.5 16.5h5"/>',
    chevronRight: '<path d="M9.5 5.5 16 12l-6.5 6.5"/>',
    chevronLeft: '<path d="M14.5 5.5 8 12l6.5 6.5"/>',
    arrowLeft: '<path d="M19 12H5"/><path d="M11 6l-6 6 6 6"/>',
    arrowUp: '<path d="M12 19V5"/><path d="M6 11l6-6 6 6"/>',
    arrowDown: '<path d="M12 5v14"/><path d="M6 13l6 6 6-6"/>',
    search: '<circle cx="11" cy="11" r="6.4"/><path d="M15.8 15.8 20.5 20.5"/>',
    filter: '<path d="M4 6h16M7 12h10M10 18h4"/>',
    wallet: '<path d="M3.5 8.5A2.5 2.5 0 0 1 6 6h12a2 2 0 0 1 2 2v1.5"/><rect x="3.5" y="8.5" width="17" height="11" rx="2.4"/><path d="M16.5 14h2"/>',
    target: '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1" fill="currentColor" stroke="none"/>',
    history: '<path d="M3.5 12a8.5 8.5 0 1 0 2.6-6.1"/><path d="M3.5 4.5V10H9"/><path d="M12 8v4.5l3 1.8"/>',
    check: '<path d="M4.5 12.5 9.5 17.5 19.5 6.5"/>',
    checkCircle: '<circle cx="12" cy="12" r="8.5"/><path d="M8 12.3 11 15.2 16.2 9.4"/>',
    alert: '<path d="M12 3.8 21 20H3z"/><path d="M12 9.5v4.4"/><circle cx="12" cy="16.8" r=".9" fill="currentColor" stroke="none"/>',
    trendUp: '<path d="M4 16.5 10 10l3.5 3.5L20 6.5"/><path d="M15 6.5h5v5"/>',
    trendDown: '<path d="M4 7.5 10 14l3.5-3.5L20 17.5"/><path d="M15 17.5h5v-5"/>',
    food: '<path d="M5 4.5v6.2a2.3 2.3 0 0 0 4.6 0V4.5"/><path d="M7.3 12.9V20"/><path d="M17.5 4.5c-1.6 1.1-2.5 3-2.5 5.4 0 1.9.9 3.2 2.5 3.2s2.5-1.3 2.5-3.2c0-2.4-.9-4.3-2.5-5.4z"/><path d="M17.5 13.1V20"/>',
    car: '<path d="M4.5 16.5v-4.2L6.6 7h10.8l2.1 5.3v4.2"/><path d="M4.5 12.5h15"/><circle cx="7.8" cy="17.8" r="1.7"/><circle cx="16.2" cy="17.8" r="1.7"/>',
    bag: '<path d="M5.2 8h13.6l1 12H4.2z"/><path d="M9 8V6.6a3 3 0 0 1 6 0V8"/>',
    gamepad: '<rect x="3" y="8.5" width="18" height="9.5" rx="4"/><path d="M7.5 12v2.5M6.2 13.3h2.6"/><circle cx="16" cy="12.5" r=".9" fill="currentColor" stroke="none"/><circle cx="18" cy="14.5" r=".9" fill="currentColor" stroke="none"/>',
    house: '<path d="M3.5 10.5 12 3.8l8.5 6.7V20a1 1 0 0 1-1 1h-5v-6h-5v6h-5a1 1 0 0 1-1-1z"/>',
    heart: '<path d="M12 20s-7.5-4.4-7.5-9.3A4.2 4.2 0 0 1 12 7.6a4.2 4.2 0 0 1 7.5 3.1C19.5 15.6 12 20 12 20z"/>',
    study: '<path d="M3.5 8.2 12 4.5l8.5 3.7L12 12z"/><path d="M7 10.5V15c0 1.4 2.2 2.6 5 2.6s5-1.2 5-2.6v-4.5"/>',
    gift: '<rect x="3.5" y="8.5" width="17" height="4" rx="1"/><path d="M5 12.5V20h14v-7.5"/><path d="M12 8.5V20"/><path d="M12 8.5C10 8.5 8 8 8 6.5A2 2 0 0 1 12 6a2 2 0 0 1 4 .5c0 1.5-2 2-4 2z"/>',
    more: '<circle cx="5.5" cy="12" r="1.6" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.6" fill="currentColor" stroke="none"/><circle cx="18.5" cy="12" r="1.6" fill="currentColor" stroke="none"/>',
    users: '<circle cx="9" cy="8" r="3.2"/><path d="M3.5 19.5c.5-3 2.9-4.7 5.5-4.7s5 1.7 5.5 4.7"/><path d="M16 5.2a3 3 0 0 1 0 5.9"/><path d="M17.4 15.2c2 .5 3.4 2.1 3.8 4.3" opacity=".55"/>',
    tags: '<path d="M11.2 3.5H20v8.8l-8.4 8.4a1.8 1.8 0 0 1-2.5 0L3.5 15.1a1.8 1.8 0 0 1 0-2.5z"/><circle cx="16.2" cy="7.6" r="1.4"/>',
    store: '<path d="M4 9.5V20h16V9.5"/><path d="M3 9.5 4.7 4h14.6L21 9.5a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0z"/>',
    sliders: '<path d="M4 7h10M18 7h2M4 12h4M12 12h8M4 17h12M20 17h0"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="17" r="2"/>',
    cpu: '<rect x="6.5" y="6.5" width="11" height="11" rx="2"/><path d="M10 3v3.5M14 3v3.5M10 17.5V21M14 17.5V21M3 10h3.5M3 14h3.5M17.5 10H21M17.5 14H21"/>',
    fileText: '<path d="M13.5 3.5H6.8A1.3 1.3 0 0 0 5.5 4.8v14.4a1.3 1.3 0 0 0 1.3 1.3h10.4a1.3 1.3 0 0 0 1.3-1.3V8z"/><path d="M13.5 3.5V8h5"/><path d="M8.5 12.5h7M8.5 16h5"/>',
    route: '<circle cx="6" cy="6" r="2.3"/><circle cx="18" cy="18" r="2.3"/><path d="M6 8.3V12a4 4 0 0 0 4 4h5.7"/>',
    flask: '<path d="M9.5 3.5h5v5.2l4.3 8.6a2.2 2.2 0 0 1-2 3.2H7.2a2.2 2.2 0 0 1-2-3.2l4.3-8.6z"/><path d="M7 14.5h10"/>',
    wrench: '<path d="M20.5 5.6a5.4 5.4 0 0 1-7 6.9L6.4 19.6a2.1 2.1 0 0 1-3-3l7.1-7.1a5.4 5.4 0 0 1 6.9-7l-2.9 2.9 1.9 1.9z"/>',
    list: '<path d="M9 6.5h11M9 12h11M9 17.5h11"/><circle cx="5" cy="6.5" r="1.1" fill="currentColor" stroke="none"/><circle cx="5" cy="12" r="1.1" fill="currentColor" stroke="none"/><circle cx="5" cy="17.5" r="1.1" fill="currentColor" stroke="none"/>',
    activity: '<path d="M3 12.5h4l2.5-7 4 14 2.5-7H21"/>',
    grid: '<rect x="4" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.6"/>',
    calendar: '<rect x="3.8" y="5.5" width="16.4" height="15" rx="2"/><path d="M3.8 10h16.4M8.3 3.2v4.2M15.7 3.2v4.2"/>',
    download: '<path d="M12 4v11.5"/><path d="M7.5 11 12 15.5 16.5 11"/><path d="M4.5 20h15"/>',
    refresh: '<path d="M20 11a8 8 0 1 0-2.3 5.9"/><path d="M20 4.5V11h-6"/>',
    edit: '<path d="M12 20h8"/><path d="M16.2 3.9a2.5 2.5 0 0 1 3.5 3.5L7.8 19.3H4.3v-3.5z"/>',
    trash: '<path d="M4.5 7h15"/><path d="M9.5 7V4.5h5V7"/><path d="M6.5 7l.9 12.5a1.5 1.5 0 0 0 1.5 1.4h6.2a1.5 1.5 0 0 0 1.5-1.4L17.5 7"/>',
    eye: '<path d="M2.8 12S6 6.2 12 6.2 21.2 12 21.2 12 18 17.8 12 17.8 2.8 12 2.8 12z"/><circle cx="12" cy="12" r="3"/>',
    key: '<circle cx="8" cy="15.5" r="4"/><path d="M10.9 12.6 20 3.5"/><path d="M16.4 7.1l2.4 2.4M18.9 4.6l2.4 2.4"/>',
    code: '<path d="M8.5 8 4 12l4.5 4M15.5 8 20 12l-4.5 4"/>',
    play: '<path d="M8 5.5 19 12 8 18.5z"/>',
    shield: '<path d="M12 3.2 20 6v6c0 5-3.5 8-8 9.3-4.5-1.3-8-4.3-8-9.3V6z"/><path d="M8.8 12.2 11.4 14.8 15.6 10"/>',
    logout: '<path d="M9.5 20H5.5A1.5 1.5 0 0 1 4 18.5v-13A1.5 1.5 0 0 1 5.5 4h4"/><path d="M15 8.5 18.5 12 15 15.5"/><path d="M18.5 12H9.5"/>',
    moon: '<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/>',
    info: '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5"/><circle cx="12" cy="8.3" r=".9" fill="currentColor" stroke="none"/>',
    clock: '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3.2 2"/>',
    arrowRight: '<path d="M5 12h14"/><path d="M13 6l6 6-6 6"/>',
    close: '<path d="M6 6l12 12M18 6 6 18"/>',
    minus: '<path d="M6 12h12"/>',
    star: '<path d="M12 3.8l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 17.1l-5.2 2.8 1-5.8L3.5 10l5.9-.9z"/>'
  };

  function icon(name, size) {
    const body = ICONS[name] || ICONS.info;
    const s = size || 20;
    return `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${body}</svg>`;
  }

  function hydrate(root) {
    (root || document).querySelectorAll('i[data-icon]').forEach(function (el) {
      el.outerHTML = icon(el.dataset.icon, parseInt(el.dataset.size, 10));
    });
  }

  const STATUS = `
    <div class="sb-left">9:41</div>
    <div class="sb-right">
      <svg width="17" height="12" viewBox="0 0 17 12" fill="currentColor"><rect x="0" y="7.5" width="3" height="4.5" rx="1"/><rect x="4.5" y="5.2" width="3" height="6.8" rx="1"/><rect x="9" y="2.6" width="3" height="9.4" rx="1"/><rect x="13.5" y="0" width="3" height="12" rx="1"/></svg>
      <svg width="16" height="12" viewBox="0 0 16 12" fill="currentColor"><path d="M8 10.6a1.5 1.5 0 1 1 0 .1zM4.6 7.2a4.8 4.8 0 0 1 6.8 0l-1.2 1.2a3.1 3.1 0 0 0-4.4 0zM1.4 4a9.3 9.3 0 0 1 13.2 0l-1.2 1.2a7.6 7.6 0 0 0-10.8 0z"/></svg>
      <svg width="25" height="12" viewBox="0 0 25 12" fill="none"><rect x=".8" y=".8" width="20.4" height="10.4" rx="3.2" stroke="currentColor" stroke-opacity=".42" stroke-width="1.1"/><rect x="2.4" y="2.4" width="15" height="7.2" rx="1.9" fill="currentColor"/><path d="M22.6 4.2v3.6c1.2-.3 1.8-1 1.8-1.8s-.6-1.5-1.8-1.8z" fill="currentColor" fill-opacity=".42"/></svg>
    </div>`;

  const TABS = [
    { key: 'home', label: '首页', icon: 'home', href: 'home.html' },
    { key: 'bills', label: '账本', icon: 'book', href: 'bills.html' },
    { key: 'fab' },
    { key: 'diagnosis', label: '诊断', icon: 'chart', href: 'diagnosis.html' },
    { key: 'profile', label: '我的', icon: 'user', href: 'profile.html' }
  ];

  function tabbar(active) {
    return '<nav class="tabbar">' + TABS.map(function (t) {
      if (t.key === 'fab') {
        return '<div class="fab-slot"><a class="fab" href="entry.html" aria-label="记一笔"><i data-icon="plus" data-size="25"></i></a></div>';
      }
      return `<a class="tab${t.key === active ? ' active' : ''}" href="${t.href}">
        <i data-icon="${t.icon}" data-size="22"></i><span>${t.label}</span>
        ${t.key === 'home' && active === 'home' ? '' : ''}
      </a>`;
    }).join('') + '</nav>';
  }

  function chrome(opts) {
    const o = opts || {};
    const frame = document.querySelector('.frame');
    if (!frame) return;
    const sb = `<div class="statusbar${o.dark ? ' on-dark' : ''}">${STATUS}</div>`;
    frame.insertAdjacentHTML('afterbegin', sb);
    if (o.tab) frame.insertAdjacentHTML('beforeend', tabbar(o.tab));
    hydrate();
  }

  const ADMIN_NAV = [
    { grp: '总览', items: [{ key: 'dashboard', label: '数据概览', icon: 'grid', href: 'admin-dashboard.html' }] },
    {
      grp: '基础数据', items: [
        { key: 'users', label: '用户管理', icon: 'users', href: 'admin-users.html' },
        { key: 'categories', label: '分类体系', icon: 'tags', href: 'admin-categories.html' },
        { key: 'merchants', label: '商户库', icon: 'store', href: 'admin-merchants.html' },
        { key: 'params', label: '系统参数', icon: 'sliders', href: 'admin-params.html' }
      ]
    },
    {
      grp: 'AI 配置', items: [
        { key: 'models', label: '模型配置', icon: 'cpu', href: 'admin-models.html' },
        { key: 'prompts', label: 'Prompt 模板', icon: 'fileText', href: 'admin-prompts.html' },
        { key: 'rules', label: '分类规则', icon: 'route', href: 'admin-rules.html' },
        { key: 'clstest', label: '分类测试', icon: 'flask', href: 'admin-rules-test.html' }
      ]
    },
    {
      grp: '运行观测', items: [
        { key: 'tools', label: '工具中心', icon: 'wrench', href: 'admin-tools.html' },
        { key: 'tool-logs', label: '工具调用日志', icon: 'list', href: 'admin-tool-logs.html' },
        { key: 'ai-logs', label: 'AI 调用观测', icon: 'activity', href: 'admin-ai-logs.html' }
      ]
    }
  ];

  function admin(opts) {
    const o = opts || {};
    const side = document.getElementById('side');
    if (side) {
      side.innerHTML = `
        <div class="brand">
          <div class="avatar" style="width:34px;height:34px;border-radius:11px;font-size:13px">钱</div>
          <div><b>钱袋子 Agent</b><div style="font-size:10px;color:#69738A;margin-top:2px">管理后台</div></div>
        </div>
        <div class="grp">运营</div>
        <a href="../index.html" style="color:#8A94A8"><i data-icon="chevronLeft" data-size="15"></i>返回原型总览</a>
        ${ADMIN_NAV.map(function (g) {
          return `<div class="grp">${g.grp}</div>` + g.items.map(function (it) {
            return `<a class="${it.key === o.active ? 'on' : ''}" href="${it.href}"><i data-icon="${it.icon}" data-size="17"></i>${it.label}</a>`;
          }).join('');
        }).join('')}
        <div style="flex:1"></div>
        <a href="#" style="color:#8A94A8"><i data-icon="logout" data-size="17"></i>退出登录</a>`;
    }
    const top = document.getElementById('top');
    if (top) {
      top.innerHTML = `
        <h1>${o.title || ''}</h1>
        ${o.sub ? `<span class="chip outline">${o.sub}</span>` : ''}
        <div class="grow"></div>
        <div class="hstack" style="gap:10px">
          <div class="input" style="height:34px;width:210px;background:#F7F8FA"><i data-icon="search" data-size="15"></i><span class="ph" style="font-size:12px">搜索用户 / 流水 / 日志</span></div>
          <div class="icon-btn" style="background:#F7F8FA;box-shadow:none"><i data-icon="bell" data-size="17"></i></div>
          <div class="avatar sm">管</div>
        </div>`;
    }
    hydrate();
  }

  global.UI = { icon: icon, hydrate: hydrate, chrome: chrome, admin: admin, ICONS: ICONS };
})(window);