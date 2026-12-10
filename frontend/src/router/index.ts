import { createRouter, createWebHashHistory, type RouteRecordRaw } from 'vue-router'

const userChildren: RouteRecordRaw[] = [
  { path: '', redirect: '/home' },
  { path: 'login', name: 'login', component: () => import('../pages/user/LoginPage.vue'), meta: { title: '登录', bare: true } },
  { path: 'home', name: 'home', component: () => import('../pages/user/HomePage.vue'), meta: { title: '首页', tab: 'home' } },
  { path: 'entry', name: 'entry', component: () => import('../pages/user/EntryPage.vue'), meta: { title: '记一笔' } },
  { path: 'entry-ai', name: 'entry-ai', component: () => import('../pages/user/EntryAiPage.vue'), meta: { title: 'AI 记账' } },
  { path: 'entry-import', name: 'entry-import', component: () => import('../pages/user/EntryImportPage.vue'), meta: { title: 'Excel 导入' } },
  { path: 'bills', name: 'bills', component: () => import('../pages/user/BillsPage.vue'), meta: { title: '我的账本', tab: 'bills' } },
  { path: 'budget', name: 'budget', component: () => import('../pages/user/BudgetPage.vue'), meta: { title: '预算', tab: 'bills' } },
  { path: 'diagnosis', name: 'diagnosis', component: () => import('../pages/user/DiagnosisPage.vue'), meta: { title: '消费诊断', tab: 'diagnosis' } },
  { path: 'chat', name: 'chat', component: () => import('../pages/user/ChatPage.vue'), meta: { title: '财务问答' } },
  { path: 'report', name: 'report', component: () => import('../pages/user/ReportPage.vue'), meta: { title: '周报月报', tab: 'diagnosis' } },
  { path: 'profile', name: 'profile', component: () => import('../pages/user/ProfilePage.vue'), meta: { title: '我的', tab: 'profile' } }
]

const adminChildren: RouteRecordRaw[] = [
  { path: '', redirect: '/admin/dashboard' },
  { path: 'dashboard', name: 'admin-dashboard', component: () => import('../pages/admin/DashboardPage.vue'), meta: { title: '数据概览', active: 'dashboard' } },
  { path: 'users', name: 'admin-users', component: () => import('../pages/admin/UsersPage.vue'), meta: { title: '用户管理', active: 'users' } },
  { path: 'categories', name: 'admin-categories', component: () => import('../pages/admin/CategoriesPage.vue'), meta: { title: '分类体系', active: 'categories' } },
  { path: 'merchants', name: 'admin-merchants', component: () => import('../pages/admin/MerchantsPage.vue'), meta: { title: '商户库', active: 'merchants' } },
  { path: 'params', name: 'admin-params', component: () => import('../pages/admin/ParamsPage.vue'), meta: { title: '系统参数', active: 'params' } },
  { path: 'models', name: 'admin-models', component: () => import('../pages/admin/ModelsPage.vue'), meta: { title: 'AI 模型配置', active: 'models' } },
  { path: 'prompts', name: 'admin-prompts', component: () => import('../pages/admin/PromptsPage.vue'), meta: { title: 'Prompt 模板', active: 'prompts' } },
  { path: 'rules', name: 'admin-rules', component: () => import('../pages/admin/RulesPage.vue'), meta: { title: '分类规则', active: 'rules' } },
  { path: 'rules-test', name: 'admin-rules-test', component: () => import('../pages/admin/RulesTestPage.vue'), meta: { title: '分类测试', active: 'clstest' } },
  { path: 'tools', name: 'admin-tools', component: () => import('../pages/admin/ToolsPage.vue'), meta: { title: '工具中心', active: 'tools' } },
  { path: 'tool-logs', name: 'admin-tool-logs', component: () => import('../pages/admin/ToolLogsPage.vue'), meta: { title: '工具调用日志', active: 'tool-logs' } },
  { path: 'ai-logs', name: 'admin-ai-logs', component: () => import('../pages/admin/AiLogsPage.vue'), meta: { title: 'AI 调用观测', active: 'ai-logs' } }
]

const router = createRouter({
  history: createWebHashHistory(),
  routes: [
    {
      path: '/',
      component: () => import('../layouts/UserShell.vue'),
      children: userChildren
    },
    {
      path: '/admin',
      component: () => import('../layouts/AdminShell.vue'),
      meta: { requiresAdmin: true },
      children: adminChildren
    },
    { path: '/:pathMatch(.*)*', redirect: '/home' }
  ]
})

router.afterEach((to) => {
  const title = (to.meta.title as string) || '钱袋子 Agent'
  document.title = `${title} · 钱袋子 Agent`
})

export default router