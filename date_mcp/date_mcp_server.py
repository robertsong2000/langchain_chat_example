#!/usr/bin/env python3
"""
日期时间MCP服务器
提供获取当前时间、时区转换等功能
"""

import json
import datetime
import pytz
from datetime import datetime as dt
from typing import Dict, Any, Optional

class DateMCPServer:
    """日期时间MCP服务器类"""
    
    def __init__(self):
        self.name = "date_time_mcp"
        self.version = "1.0.0"
        self.description = "提供日期时间相关功能的MCP服务器"
    
    def get_current_time(self, timezone: str = "UTC") -> Dict[str, Any]:
        """获取当前时间
        
        Args:
            timezone: 时区字符串，如 'UTC', 'Asia/Shanghai', 'America/New_York'
            
        Returns:
            包含当前时间信息的字典
        """
        try:
            if timezone.upper() == "UTC":
                current_time = dt.utcnow()
                tz_name = "UTC"
            else:
                tz = pytz.timezone(timezone)
                current_time = dt.now(tz)
                tz_name = timezone
            
            return {
                "status": "success",
                "data": {
                    "datetime": current_time.isoformat(),
                    "timezone": tz_name,
                    "year": current_time.year,
                    "month": current_time.month,
                    "day": current_time.day,
                    "hour": current_time.hour,
                    "minute": current_time.minute,
                    "second": current_time.second,
                    "weekday": current_time.strftime("%A"),
                    "weekday_cn": ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"][current_time.weekday()],
                    "timestamp": int(current_time.timestamp())
                }
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"获取时间失败: {str(e)}"
            }
    
    def convert_timezone(self, source_time: str, source_tz: str, target_tz: str) -> Dict[str, Any]:
        """转换时区
        
        Args:
            source_time: 源时间字符串 (ISO格式)
            source_tz: 源时区
            target_tz: 目标时区
            
        Returns:
            转换后的时间信息
        """
        try:
            # 解析源时间
            source_dt = dt.fromisoformat(source_time.replace('Z', '+00:00'))
            
            # 设置源时区
            if source_tz.upper() == "UTC":
                source_dt = pytz.utc.localize(source_dt)
            else:
                source_dt = pytz.timezone(source_tz).localize(source_dt)
            
            # 转换到目标时区
            if target_tz.upper() == "UTC":
                target_dt = source_dt.astimezone(pytz.utc)
            else:
                target_dt = source_dt.astimezone(pytz.timezone(target_tz))
            
            return {
                "status": "success",
                "data": {
                    "original_time": source_time,
                    "original_timezone": source_tz,
                    "converted_time": target_dt.isoformat(),
                    "target_timezone": target_tz,
                    "time_difference_hours": (target_dt.utcoffset().total_seconds() - source_dt.utcoffset().total_seconds()) / 3600
                }
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"时区转换失败: {str(e)}"
            }
    
    def get_timezones(self) -> Dict[str, Any]:
        """获取常用时区列表"""
        common_timezones = [
            "UTC",
            "Asia/Shanghai",
            "Asia/Tokyo",
            "America/New_York",
            "America/Los_Angeles",
            "Europe/London",
            "Europe/Paris",
            "Australia/Sydney"
        ]
        
        return {
            "status": "success",
            "data": {
                "timezones": common_timezones,
                "count": len(common_timezones)
            }
        }
    
    def format_datetime(self, datetime_str: str, format_str: str = "%Y-%m-%d %H:%M:%S") -> Dict[str, Any]:
        """格式化日期时间
        
        Args:
            datetime_str: 日期时间字符串 (ISO格式)
            format_str: 格式化字符串
            
        Returns:
            格式化后的时间字符串
        """
        try:
            dt_obj = dt.fromisoformat(datetime_str.replace('Z', '+00:00'))
            formatted = dt_obj.strftime(format_str)
            
            return {
                "status": "success",
                "data": {
                    "original": datetime_str,
                    "formatted": formatted,
                    "format": format_str
                }
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"格式化失败: {str(e)}"
            }

def main():
    """主函数，用于测试MCP服务器"""
    server = DateMCPServer()
    
    print("=== 日期时间MCP服务器测试 ===")
    
    # 测试获取当前时间
    print("\n1. 获取当前UTC时间:")
    result = server.get_current_time("UTC")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    print("\n2. 获取上海当前时间:")
    result = server.get_current_time("Asia/Shanghai")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    print("\n3. 时区转换示例:")
    now = dt.utcnow().isoformat()
    result = server.convert_timezone(now, "UTC", "Asia/Shanghai")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    print("\n4. 获取常用时区列表:")
    result = server.get_timezones()
    print(json.dumps(result, indent=2, ensure_ascii=False))
    
    print("\n5. 格式化时间:")
    result = server.format_datetime(dt.utcnow().isoformat(), "%Y年%m月%d日 %H:%M")
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()