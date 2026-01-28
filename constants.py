# constants.py

contact_id_cookies = {
    'language': 'fr',
    'CookieConsent': '{stamp:%27LybhaooOijBXINhqRlxmu8Ss3zGW8M+hZuSP3tQdi8G3NXezC3gKBQ==%27%2Cnecessary:true%2Cpreferences:true%2Cstatistics:true%2Cmarketing:true%2Cmethod:%27explicit%27%2Cver:1%2Cutc:1768972466109%2Cregion:%27in%27}',
    '_ga': 'GA1.1.1012210935.1768972466',
    '_hjSessionUser_12093': 'eyJpZCI6IjliMzNmZTE2LTIyMTItNTNjZC04ZTI2LTYyZmFlZjRhZGUxMyIsImNyZWF0ZWQiOjE3Njg5NzI0NjYzOTIsImV4aXN0aW5nIjp0cnVlfQ==',
    '_hjSession_12093': 'eyJpZCI6IjUwZWZiZWYyLWJmNDEtNGYyYS1iYzdmLTI3YzI2ZjcyNjY2MiIsImMiOjE3NjkwNTcyMTQ1MjUsInMiOjEsInIiOjEsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowLCJzcCI6MH0=',
    '_ga_F3CK29MR4V': 'GS2.1.s1769057214$o2$g1$t1769057262$j12$l0$h0',
}

contact_id_headers = {
    'accept': 'application/json, text/javascript, */*; q=0.01',
    'accept-language': 'en-US,en;q=0.9',
    'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
    'origin': 'https://www.ipi.be',
    'priority': 'u=1, i',
    'referer': 'https://www.ipi.be/agent-immobilier?location=Wavre',
    'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
    'x-requested-with': 'XMLHttpRequest',
    # 'cookie': 'language=fr; CookieConsent={stamp:%27LybhaooOijBXINhqRlxmu8Ss3zGW8M+hZuSP3tQdi8G3NXezC3gKBQ==%27%2Cnecessary:true%2Cpreferences:true%2Cstatistics:true%2Cmarketing:true%2Cmethod:%27explicit%27%2Cver:1%2Cutc:1768972466109%2Cregion:%27in%27}; _ga=GA1.1.1012210935.1768972466; _hjSessionUser_12093=eyJpZCI6IjliMzNmZTE2LTIyMTItNTNjZC04ZTI2LTYyZmFlZjRhZGUxMyIsImNyZWF0ZWQiOjE3Njg5NzI0NjYzOTIsImV4aXN0aW5nIjp0cnVlfQ==; _hjSession_12093=eyJpZCI6IjUwZWZiZWYyLWJmNDEtNGYyYS1iYzdmLTI3YzI2ZjcyNjY2MiIsImMiOjE3NjkwNTcyMTQ1MjUsInMiOjEsInIiOjEsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowLCJzcCI6MH0=; _ga_F3CK29MR4V=GS2.1.s1769057214$o2$g1$t1769057262$j12$l0$h0',
}

contact_id_url = 'https://www.ipi.be/ajax/broker/map/data'

pdp_headers  = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'none',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
    # 'cookie': 'language=fr; CookieConsent={stamp:%27LybhaooOijBXINhqRlxmu8Ss3zGW8M+hZuSP3tQdi8G3NXezC3gKBQ==%27%2Cnecessary:true%2Cpreferences:true%2Cstatistics:true%2Cmarketing:true%2Cmethod:%27explicit%27%2Cver:1%2Cutc:1768972466109%2Cregion:%27in%27}; _ga=GA1.1.1012210935.1768972466; _hjSessionUser_12093=eyJpZCI6IjliMzNmZTE2LTIyMTItNTNjZC04ZTI2LTYyZmFlZjRhZGUxMyIsImNyZWF0ZWQiOjE3Njg5NzI0NjYzOTIsImV4aXN0aW5nIjp0cnVlfQ==; _hjSession_12093=eyJpZCI6IjVhMjBkODQ3LWQ5ZDItNDkxOS1iMzZiLTBjMGQyODhmYzM5ZiIsImMiOjE3Njk0ODg5MTg4NDMsInMiOjEsInIiOjEsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowLCJzcCI6MX0=; _ga_F3CK29MR4V=GS2.1.s1769488917$o4$g1$t1769489170$j41$l0$h0',
}
base_url = 'https://www.ipi.be/agent-immobilier/'