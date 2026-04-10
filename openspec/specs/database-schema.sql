-- 多人記帳分帳應用 - 數據庫初始化腳本
-- 創建日期: 2026-04-10
-- 數據庫: PostgreSQL 13+

-- ============================================
-- 1. 用戶管理表
-- ============================================

-- 用戶表
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username VARCHAR(100) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    display_name VARCHAR(100),
    avatar_url VARCHAR(255),
    phone_number VARCHAR(20),
    is_active BOOLEAN DEFAULT true,
    last_login_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP,
    
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_is_active (is_active)
);

-- ============================================
-- 2. 群組管理表
-- ============================================

-- 群組表
CREATE TABLE groups (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    description TEXT,
    owner_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    currency VARCHAR(3) DEFAULT 'CNY',
    icon_url VARCHAR(255),
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP,
    
    INDEX idx_owner_id (owner_id),
    INDEX idx_is_active (is_active),
    INDEX idx_created_at (created_at)
);

-- 群組成員表
CREATE TABLE group_members (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id UUID NOT NULL REFERENCES groups(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    role VARCHAR(50) DEFAULT 'member', -- 'admin', 'member'
    joined_at TIMESTAMP DEFAULT NOW(),
    is_active BOOLEAN DEFAULT true,
    notes TEXT,
    
    UNIQUE(group_id, user_id),
    INDEX idx_group_id (group_id),
    INDEX idx_user_id (user_id),
    INDEX idx_group_user (group_id, user_id)
);

-- ============================================
-- 3. 交易管理表
-- ============================================

-- 交易表
CREATE TABLE transactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id UUID NOT NULL REFERENCES groups(id) ON DELETE CASCADE,
    paid_by_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    description VARCHAR(200) NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    category VARCHAR(50), -- 'food', 'transport', 'accommodation', 'entertainment', 'utilities', 'other'
    split_type VARCHAR(50) DEFAULT 'equal', -- 'equal', 'percentage', 'amount', 'custom'
    transaction_date DATE NOT NULL,
    created_by_id UUID NOT NULL REFERENCES users(id) ON DELETE SET NULL,
    receipt_url VARCHAR(255),
    notes TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP,
    
    INDEX idx_group_id (group_id),
    INDEX idx_paid_by_id (paid_by_id),
    INDEX idx_transaction_date (transaction_date),
    INDEX idx_created_by_id (created_by_id),
    INDEX idx_split_type (split_type)
);

-- 分帳明細表
CREATE TABLE splits (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    transaction_id UUID NOT NULL REFERENCES transactions(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    amount DECIMAL(12, 2) NOT NULL, -- 應付的金額
    percentage DECIMAL(5, 2), -- 按百分比分帳時使用
    notes TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    
    UNIQUE(transaction_id, user_id),
    INDEX idx_transaction_id (transaction_id),
    INDEX idx_user_id (user_id),
    INDEX idx_amount (amount)
);

-- ============================================
-- 4. 結算管理表
-- ============================================

-- 結算表 (記錄兩個用戶之間的債務關係)
CREATE TABLE settlements (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id UUID NOT NULL REFERENCES groups(id) ON DELETE CASCADE,
    debtor_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE, -- 欠債者
    creditor_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE, -- 債權者
    amount DECIMAL(12, 2) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending', -- 'pending', 'settled', 'cancelled'
    settled_at TIMESTAMP,
    settlement_date DATE,
    payment_method VARCHAR(100), -- 'cash', 'bank_transfer', 'alipay', 'wechat', 'other'
    notes TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    deleted_at TIMESTAMP,
    
    INDEX idx_group_id (group_id),
    INDEX idx_debtor_id (debtor_id),
    INDEX idx_creditor_id (creditor_id),
    INDEX idx_status (status),
    INDEX idx_created_at (created_at)
);

-- ============================================
-- 5. 餘額統計表 (緩存表，用於性能優化)
-- ============================================

-- 群組成員的淨餘額統計
CREATE TABLE member_balances (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    group_id UUID NOT NULL REFERENCES groups(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    total_paid DECIMAL(12, 2) DEFAULT 0, -- 該成員支付的總金額
    total_owed DECIMAL(12, 2) DEFAULT 0, -- 該成員應付的總金額
    net_balance DECIMAL(12, 2) DEFAULT 0, -- 淨餘額（正數表示別人欠他，負數表示他欠別人）
    updated_at TIMESTAMP DEFAULT NOW(),
    
    UNIQUE(group_id, user_id),
    INDEX idx_group_id (group_id),
    INDEX idx_user_id (user_id)
);

-- ============================================
-- 6. 審計和日誌表
-- ============================================

-- 操作日誌表
CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    group_id UUID REFERENCES groups(id) ON DELETE SET NULL,
    action_type VARCHAR(100), -- 'create_transaction', 'update_transaction', 'settle', etc.
    entity_type VARCHAR(100), -- 'transaction', 'settlement', 'group', etc.
    entity_id UUID,
    old_value JSONB, -- 舊值
    new_value JSONB, -- 新值
    ip_address VARCHAR(45),
    user_agent TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    
    INDEX idx_user_id (user_id),
    INDEX idx_group_id (group_id),
    INDEX idx_action_type (action_type),
    INDEX idx_created_at (created_at)
);

-- ============================================
-- 7. 創建索引優化查詢
-- ============================================

-- 複合索引 - 常用查詢優化
CREATE INDEX idx_transactions_group_date ON transactions(group_id, transaction_date DESC);
CREATE INDEX idx_transactions_paid_by_group ON transactions(paid_by_id, group_id);
CREATE INDEX idx_splits_group_user ON splits(transaction_id, user_id);

-- 複合索引 - 結算查詢優化
CREATE INDEX idx_settlements_group_users ON settlements(group_id, debtor_id, creditor_id);
CREATE INDEX idx_settlements_group_status ON settlements(group_id, status);

-- 複合索引 - 成員查詢優化
CREATE INDEX idx_group_members_group ON group_members(group_id, is_active);
CREATE INDEX idx_group_members_user ON group_members(user_id, is_active);

-- ============================================
-- 8. 創建觸發器 (更新時間戳)
-- ============================================

CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- 為各表添加 updated_at 觸發器
CREATE TRIGGER update_users_updated_at BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_groups_updated_at BEFORE UPDATE ON groups
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_transactions_updated_at BEFORE UPDATE ON transactions
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_splits_updated_at BEFORE UPDATE ON splits
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_settlements_updated_at BEFORE UPDATE ON settlements
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- ============================================
-- 9. 創建視圖 (簡化查詢)
-- ============================================

-- 視圖：群組的所有交易詳情（包括支付者和分帳者信息）
CREATE VIEW v_transaction_details AS
SELECT 
    t.id,
    t.group_id,
    t.description,
    t.amount,
    t.category,
    t.split_type,
    t.transaction_date,
    u_paid.id as paid_by_id,
    u_paid.display_name as paid_by_name,
    u_paid.avatar_url as paid_by_avatar,
    u_created.id as created_by_id,
    u_created.display_name as created_by_name,
    count(s.id) as split_count,
    t.created_at
FROM transactions t
LEFT JOIN users u_paid ON t.paid_by_id = u_paid.id
LEFT JOIN users u_created ON t.created_by_id = u_created.id
LEFT JOIN splits s ON t.id = s.transaction_id
WHERE t.deleted_at IS NULL
GROUP BY t.id, u_paid.id, u_created.id;

-- 視圖：群組成員間的結算情況
CREATE VIEW v_settlement_summary AS
SELECT 
    s.group_id,
    u_debtor.id as debtor_id,
    u_debtor.display_name as debtor_name,
    u_creditor.id as creditor_id,
    u_creditor.display_name as creditor_name,
    SUM(CASE WHEN s.status = 'pending' THEN s.amount ELSE 0 END) as pending_amount,
    SUM(CASE WHEN s.status = 'settled' THEN s.amount ELSE 0 END) as settled_amount,
    MAX(s.created_at) as last_update
FROM settlements s
LEFT JOIN users u_debtor ON s.debtor_id = u_debtor.id
LEFT JOIN users u_creditor ON s.creditor_id = u_creditor.id
WHERE s.deleted_at IS NULL
GROUP BY s.group_id, u_debtor.id, u_creditor.id;

-- ============================================
-- 10. 創建存儲函數 (業務邏輯)
-- ============================================

-- 函數：計算用戶在群組中的淨餘額
CREATE OR REPLACE FUNCTION calculate_user_balance(
    p_group_id UUID,
    p_user_id UUID
)
RETURNS TABLE(
    total_paid DECIMAL,
    total_owed DECIMAL,
    net_balance DECIMAL
) AS $$
DECLARE
    v_total_paid DECIMAL(12, 2);
    v_total_owed DECIMAL(12, 2);
BEGIN
    -- 計算該用戶支付的總金額
    SELECT COALESCE(SUM(amount), 0) INTO v_total_paid
    FROM transactions
    WHERE group_id = p_group_id 
        AND paid_by_id = p_user_id
        AND deleted_at IS NULL;
    
    -- 計算該用戶應付的總金額
    SELECT COALESCE(SUM(amount), 0) INTO v_total_owed
    FROM splits
    WHERE user_id = p_user_id
        AND transaction_id IN (
            SELECT id FROM transactions 
            WHERE group_id = p_group_id 
                AND deleted_at IS NULL
        );
    
    RETURN QUERY SELECT v_total_paid, v_total_owed, (v_total_paid - v_total_owed);
END;
$$ LANGUAGE plpgsql;

-- ============================================
-- 11. 插入示例數據 (用於測試)
-- ============================================

-- 插入示例用戶
INSERT INTO users (username, email, password_hash, display_name) VALUES
('user1', 'user1@example.com', 'hashed_password_1', '小明'),
('user2', 'user2@example.com', 'hashed_password_2', '小王'),
('user3', 'user3@example.com', 'hashed_password_3', '小李'),
('user4', 'user4@example.com', 'hashed_password_4', '小劉')
ON CONFLICT (username) DO NOTHING;

-- 插入示例群組
INSERT INTO groups (name, description, owner_id, currency) 
SELECT '室友消費', '三人室友共同消費', id, 'CNY' FROM users WHERE username = 'user1'
ON CONFLICT DO NOTHING;

-- 插入示例群組成員
INSERT INTO group_members (group_id, user_id, role) 
SELECT g.id, u.id, CASE WHEN u.username = 'user1' THEN 'admin' ELSE 'member' END
FROM groups g, users u
WHERE g.name = '室友消費' AND u.username IN ('user1', 'user2', 'user3')
ON CONFLICT (group_id, user_id) DO NOTHING;

-- ============================================
-- 數據庫設計説明
-- ============================================
/*

核心表說明：

1. users - 用戶表
   - 存儲所有用戶信息
   - 支持軟刪除 (deleted_at)

2. groups - 群組表
   - 表示一個消費群組
   - 包含群組基本信息和擁有者

3. group_members - 群組成員表
   - 記錄用戶和群組的關係
   - 支持不同的角色 (admin/member)

4. transactions - 交易表
   - 記錄群組內的消費交易
   - 包含金額、分類、分帳類型等

5. splits - 分帳明細表
   - 記錄每筆交易中每個人應付的金額
   - 支持不同的分帳方式

6. settlements - 結算表
   - 記錄用戶間的債務關係
   - 包含結算狀態和支付方式

7. member_balances - 餘額統計表
   - 用於性能優化，快速查詢用戶餘額
   - 需要定期更新或觸發更新

8. audit_logs - 審計日誌表
   - 記錄所有重要操作
   - 用於數據安全和審計

性能考慮：
- 添加了多個索引以加速常見查詢
- 使用視圖簡化複雜查詢
- 使用存儲函數優化業務邏輯
- member_balances 表用於緩存實時統計

軟刪除：
- 大多數表都支持軟刪除 (deleted_at)
- 查詢時需要檢查 deleted_at IS NULL

*/
