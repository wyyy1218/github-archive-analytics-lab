"""
实体数据转换器
"""
import pandas as pd
import json
from typing import Dict, List, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class EntityTransformer:
    """实体数据转换器"""
    
    @staticmethod
    def transform_users(users_data: List[Dict]) -> pd.DataFrame:
        """转换用户数据"""
        if not users_data:
            return pd.DataFrame()
        
        df = pd.DataFrame(users_data)
        
        # 标准化字段名
        column_mapping = {
            'user_id': 'user_id',
            'login': 'login',
            'avatar_url': 'avatar_url',
            'url': 'profile_url',
            'type': 'user_type'
        }
        
        # 重命名列
        for old_name, new_name in column_mapping.items():
            if old_name in df.columns:
                df = df.rename(columns={old_name: new_name})
        
        # 确保必需字段
        required_columns = ['user_id', 'login']
        for col in required_columns:
            if col not in df.columns:
                df[col] = None
        
        # 数据类型转换
        if 'user_id' in df.columns:
            df['user_id'] = pd.to_numeric(df['user_id'], errors='coerce').astype('Int64')
        
        # 去重
        df = df.drop_duplicates(subset=['user_id'], keep='first')
        
        logger.info(f"转换用户数据: {len(df)} 条记录")
        return df
    
    @staticmethod
    def transform_repositories(repos_data: List[Dict]) -> pd.DataFrame:
        """转换仓库数据"""
        if not repos_data:
            return pd.DataFrame()
        
        df = pd.DataFrame(repos_data)
        
        # 标准化字段名
        column_mapping = {
            'repo_id': 'repo_id',
            'name': 'full_name',
            'url': 'repo_url'
        }
        
        # 重命名列
        for old_name, new_name in column_mapping.items():
            if old_name in df.columns:
                df = df.rename(columns={old_name: new_name})
        
        # 解析owner和repo_name
        if 'full_name' in df.columns:
            df[['owner_login', 'repo_name']] = df['full_name'].apply(
                lambda x: pd.Series(x.split('/', 1) if '/' in str(x) else [None, x])
            )
        
        # 确保必需字段
        required_columns = ['repo_id', 'full_name']
        for col in required_columns:
            if col not in df.columns:
                df[col] = None
        
        # 数据类型转换
        if 'repo_id' in df.columns:
            df['repo_id'] = pd.to_numeric(df['repo_id'], errors='coerce').astype('Int64')
        
        # 去重
        df = df.drop_duplicates(subset=['repo_id'], keep='first')
        
        logger.info(f"转换仓库数据: {len(df)} 条记录")
        return df
    
    @staticmethod
    def transform_events(events_data: List[Dict]) -> pd.DataFrame:
        """转换事件数据"""
        if not events_data:
            return pd.DataFrame()
        
        df = pd.DataFrame(events_data)
        
        # 标准化字段名
        column_mapping = {
            'event_id': 'event_id',
            'type': 'event_type',
            'created_at': 'created_at',
            'actor_id': 'actor_id',
            'repo_id': 'repo_id'
        }
        
        # 重命名列
        for old_name, new_name in column_mapping.items():
            if old_name in df.columns:
                df = df.rename(columns={old_name: new_name})
        
        # 确保必需字段
        required_columns = ['event_id', 'event_type', 'created_at']
        for col in required_columns:
            if col not in df.columns:
                df[col] = None
        
        # 数据类型转换
        id_columns = ['event_id', 'actor_id', 'repo_id']
        for col in id_columns:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce').astype('Int64')
        
        # 时间字段
        if 'created_at' in df.columns:
            df['created_at'] = pd.to_datetime(df['created_at'], errors='coerce')
        
        logger.info(f"转换事件数据: {len(df)} 条记录")
        return df
    
    @staticmethod
    def validate_data(df: pd.DataFrame, entity_type: str) -> Dict[str, Any]:
        """验证数据质量"""
        result = {
            'entity_type': entity_type,
            'total_records': len(df),
            'valid_records': 0,
            'invalid_records': 0,
            'validation_passed': True,
            'issues': []
        }
        
        if df.empty:
            result['issues'].append('数据为空')
            result['validation_passed'] = False
            return result
        
        # 检查必需字段
        required_fields_map = {
            'users': ['user_id', 'login'],
            'repositories': ['repo_id', 'full_name'],
            'events': ['event_id', 'event_type', 'created_at']
        }
        
        required_fields = required_fields_map.get(entity_type, [])
        for field in required_fields:
            if field not in df.columns:
                result['issues'].append(f'缺失必需字段: {field}')
                result['validation_passed'] = False
            elif df[field].isnull().any():
                null_count = df[field].isnull().sum()
                result['issues'].append(f'字段 {field} 有 {null_count} 个空值')
        
        # 检查重复值
        if entity_type == 'users' and 'user_id' in df.columns:
            duplicates = df['user_id'].duplicated().sum()
            if duplicates > 0:
                result['issues'].append(f'发现 {duplicates} 个重复用户ID')
        
        # 计算有效记录
        result['valid_records'] = len(df) - df.isnull().any(axis=1).sum()
        result['invalid_records'] = len(df) - result['valid_records']
        
        return result

def test_transformer():
    """测试转换器"""
    import sys
    logging.basicConfig(level=logging.INFO)
    
    # 测试数据
    test_users = [
        {'user_id': 1, 'login': 'user1', 'avatar_url': 'url1'},
        {'user_id': 2, 'login': 'user2', 'avatar_url': 'url2'},
        {'user_id': 1, 'login': 'user1_dup', 'avatar_url': 'url1_dup'}  # 重复ID
    ]
    
    transformer = EntityTransformer()
    
    # 测试用户转换
    users_df = transformer.transform_users(test_users)
    print("用户数据转换:")
    print(users_df)
    print(f"去重后: {len(users_df)} 条记录")
    
    # 测试验证
    validation = transformer.validate_data(users_df, 'users')
    print("\n数据验证:")
    for key, value in validation.items():
        print(f"  {key}: {value}")
    
    return users_df

if __name__ == "__main__":
    test_transformer()