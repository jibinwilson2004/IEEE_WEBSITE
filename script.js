// Google Analytics
window.dataLayer = window.dataLayer || [];
function gtag() { dataLayer.push(arguments); }
gtag('js', new Date());
gtag('config', 'G-04TNP3T1WR');

// Simple snap loading animation
window.addEventListener('load', function () {
    const loadingAnimation = document.getElementById('loadingAnimation');
    if (loadingAnimation) {
        setTimeout(() => {
            loadingAnimation.style.display = 'none';
        }, 100);
    }
});

function initCursorPixelTrail() {
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const coarsePointer = window.matchMedia('(pointer: coarse)').matches;

    if (reducedMotion || coarsePointer) return;

    let lastPixelTime = 0;
    const pixelDelay = 32;

    window.addEventListener('pointermove', (event) => {
        if (event.pointerType && event.pointerType !== 'mouse') return;

        const now = window.performance.now();
        if (now - lastPixelTime < pixelDelay) return;
        lastPixelTime = now;

        const pixel = document.createElement('span');
        const size = Math.random() > 0.72 ? 12 : 8;
        const offsetX = (Math.random() - 0.5) * 16;
        const offsetY = (Math.random() - 0.5) * 12;

        pixel.className = 'cursor-pixel';
        pixel.style.width = `${size}px`;
        pixel.style.height = `${size}px`;
        pixel.style.left = `${event.clientX + offsetX}px`;
        pixel.style.top = `${event.clientY + offsetY}px`;
        pixel.style.setProperty('--pixel-fall', `${22 + Math.random() * 22}px`);
        pixel.style.setProperty('--pixel-drift', `${(Math.random() - 0.5) * 18}px`);

        document.body.appendChild(pixel);
        pixel.addEventListener('animationend', () => pixel.remove(), { once: true });
    }, { passive: true });
}

//initCursorPixelTrail();

// Scroll indicator
const scrollIndicator = document.getElementById('scrollIndicator');
if (scrollIndicator) {
    window.addEventListener('scroll', function () {
        if (window.pageYOffset > 300) {
            scrollIndicator.classList.add('visible');
        } else {
            scrollIndicator.classList.remove('visible');
        }
    });

    scrollIndicator.addEventListener('click', function () {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
}

// Navbar scroll effect and mobile menu
window.addEventListener('scroll', function () {
    const navbar = document.getElementById('navbar');
    if (navbar) {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    }
});

const mobileMenu = document.getElementById('mobileMenu');
const navLinks = document.getElementById('navLinks');

if (mobileMenu && navLinks) {
    mobileMenu.addEventListener('click', function () {
        navLinks.classList.toggle('active');
        const spans = mobileMenu.querySelectorAll('span');
        if (navLinks.classList.contains('active')) {
            spans[0].style.transform = 'rotate(45deg) translate(6px, 6px)';
            spans[1].style.opacity = '0';
            spans[2].style.transform = 'rotate(-45deg) translate(6px, -6px)';
        } else {
            spans[0].style.transform = 'none';
            spans[1].style.opacity = '1';
            spans[2].style.transform = 'none';
        }
    });

    document.querySelectorAll('a[href^="#"]:not(.member-modal-linkedin):not(.member-modal-instagram)').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
                navLinks.classList.remove('active');
                const spans = mobileMenu.querySelectorAll('span');
                spans[0].style.transform = 'none';
                spans[1].style.opacity = '1';
                spans[2].style.transform = 'none';
            }
        });
    });
}

// Brutalist Intersection Observer (Pop In)
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver(function (entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
        }
    });
}, observerOptions);

document.querySelectorAll('.section-entrance, .fade-in, .slide-in-left, .slide-in-right, .feature-card').forEach(el => {
    observer.observe(el);
});

// Counter animation for stats
function animateCounter(element, target) {
    let current = 0;
    const increment = target / 30;
    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            current = target;
            clearInterval(timer);
        }
        element.textContent = Math.floor(current) + '+';
    }, 50);
}

const statsObserver = new IntersectionObserver(function (entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const statNumbers = entry.target.querySelectorAll('.stat-number');
            statNumbers.forEach(stat => {
                const target = parseInt(stat.textContent) || 0;
                if (target > 0) {
                    animateCounter(stat, target);
                }
            });
            statsObserver.unobserve(entry.target);
        }
    });
});

const statsSection = document.querySelector('.stats');
if (statsSection) {
    statsObserver.observe(statsSection);
}

// Office Bearers Year selector functionality
document.addEventListener('DOMContentLoaded', function () {
    const yearRadios = document.querySelectorAll('input[name="year"]');
    const teamGrids = document.querySelectorAll('.team-grid');

    yearRadios.forEach(radio => {
        radio.addEventListener('change', function () {
            teamGrids.forEach(grid => grid.classList.remove('active'));
            const selectedGrid = document.getElementById(`team-${this.value}`);
            if (selectedGrid) {
                selectedGrid.classList.add('active');
            }
        });
    });

    initExecomProfileModal();
});

const execomLinkedInMap = {
    '98522526': 'https://www.linkedin.com/in/minu-joy-32304312a',
    '102554882': 'https://www.linkedin.com/in/eldhose-p-sim/',
    '100089861': 'https://www.linkedin.com/in/adarsh-k-subash-43b92a290',
    '100480466': 'https://www.linkedin.com/in/adithya-mohan-336877323',
    '102227882': 'https://www.linkedin.com/in/adwaith-sabu-47a565291',
    '100091943': 'https://www.linkedin.com/in/afi-eldho-a6b067291',
    '100475266': 'https://www.linkedin.com/in/albert-aji-913704327',
    '99897401': 'https://www.linkedin.com/in/albin-eldose-32b249227',
    '100084448': 'https://www.linkedin.com/in/alen-basil-61a170291',
    '100089463': 'https://www.linkedin.com/in/anand-s-9a7a78284',
    '101601734': 'https://www.linkedin.com/in/anna-eldho-a70666379',
    '101681141': 'https://www.linkedin.com/in/basil-joy-b97964274',
    '100475335': 'https://www.linkedin.com/in/ceeya-sarah-varghese',
    '100071889': 'https://www.linkedin.com/in/delna-mariya-saji-885959290',
    '100475333': 'https://www.linkedin.com/in/faniz-fathima-p-a-b19782327',
    '100086227': 'https://www.linkedin.com/in/grace-mary-eldo-516124291',
    '100475275': 'https://www.linkedin.com/in/jovanshaji',
    '101585748': 'https://www.linkedin.com/in/krishnendubnair',
    '101636329': 'https://www.linkedin.com/in/manna-elsa-thomas-mannil-0a2a75327',
    '101540315': 'https://www.linkedin.com/in/meldrin-mary-t-j-a485a6350',
    '102211314': 'https://www.linkedin.com/in/nadhir-shafi-8a2a19276',
    '101634509': 'https://www.linkedin.com/in/neswin-easter-b49282379',
    '101585841': 'https://www.linkedin.com/in/noel-p-sony-4aa08037a',
    '102305699': 'https://www.linkedin.com/in/sona-benson-603313419',
    '100085274': 'https://www.linkedin.com/in/syno-shaji-kurian-50a069291',
    '99897081': 'https://www.linkedin.com/in/tisa-tijo-ab3068291',
    '102246994': 'https://www.linkedin.com/in/sharon-martin-baa12b340'
};

const execomInstagramMap = {
    '100089861': 'https://www.instagram.com/adarsh._vk18?igsh=cnhrZXo1bHZ1a3Zq',
    '100480466': 'https://www.instagram.com/adiithya.m?igsh=ZHhjdDZxbWdoZDli&utm_source=qr',
    '100475266': 'https://www.instagram.com/__.albert._____?igsh=MWZsbzQ3MGd6dWlicg==',
    '99897401': 'https://www.instagram.com/___albine?igsh=MWtxMXgzb21ucnljbg==',
    '101681141': 'https://www.instagram.com/___.basil._?igsh=MTFsMDBuNmZ6MGQxcw%3D%3D&utm_source=qr',
    '100475335': 'https://www.instagram.com/_cee.yaa_?igsh=OGd4Y253MHZ2dnFq',
    '100086227': 'https://www.instagram.com/_g.raceee_?igsh=MTBwNTdza3p4YjdxMg==',
    '100475275': 'https://www.instagram.com/jovan.shaji?igsh=MTllZ2k4OHNtcndvOQ==',
    '101636329': 'https://www.instagram.com/manna_elsa_?igsh=MTcxMjN3aXB0cjRxMA==',
    '102211314': 'https://www.instagram.com/nadhir_shafi?igsh=MWhtZXZqd3MzN3RqbA==',
    '101634509': 'https://www.instagram.com/its_me_neswin?igsh=MXUzdjk0Mm03Y2xpOA==',
    '102305699': 'https://www.instagram.com/_celine_sona_?igsh=MWFoeTI1cWVjczU0Yg==',
    '99897081': 'https://www.instagram.com/tisa_tijo?igsh=MXN2d2s0dzdhczJieQ=='
};

function normalizeLinkedInUrl(url) {
    if (!url) return '';
    if (url.startsWith('http://') || url.startsWith('https://')) return url;
    return `https://${url.replace(/^\/\//, '')}`;
}

function normalizeInstagramUrl(url) {
    if (!url) return '';
    if (url.startsWith('http://') || url.startsWith('https://')) return url;
    return `https://${url.replace(/^\/\//, '')}`;
}


function findExecomMemberById(membershipId) {
    if (!membershipId) return null;
    return document.querySelector(`.team-grid.active .team-member[data-membership-id="${membershipId}"]`)
        || document.querySelector(`.team-member[data-membership-id="${membershipId}"]`);
}

function activateExecomTeamForMember(memberEl) {
    const grid = memberEl.closest('.team-grid');
    if (!grid || grid.classList.contains('active')) return;

    const yearValue = grid.id.replace('team-', '');
    const radio = document.getElementById(`year-${yearValue}`);
    if (!radio) return;

    radio.checked = true;
    document.querySelectorAll('.team-grid').forEach(teamGrid => teamGrid.classList.remove('active'));
    grid.classList.add('active');
}

function initExecomProfileModal() {
    const overlay = document.getElementById('memberModalOverlay');
    if (!overlay) return;

    const modalPhoto = document.getElementById('memberModalPhoto');
    const modalName = document.getElementById('memberModalName');
    const modalRole = document.getElementById('memberModalRole');
    const modalId = document.getElementById('memberModalId');
    const modalLinkedIn = document.getElementById('memberModalLinkedIn');
    const modalInstagram = document.getElementById('memberModalInstagram');
    const closeBtn = document.getElementById('closeMemberModal');
    const modalCard = overlay.querySelector('.member-modal-card');

    function hideMemberModal() {
        overlay.classList.remove('active');
        overlay.setAttribute('aria-hidden', 'true');
        document.body.style.overflow = '';
    }

    function showMemberModal(memberEl) {
        const membershipId = memberEl.dataset.membershipId || '';
        const name = memberEl.querySelector('h3')?.textContent.trim() || '';
        const role = memberEl.querySelector('.member-role')?.textContent.trim() || '';
        const photo = memberEl.querySelector('.member-photo img');

        modalPhoto.src = photo?.src || '';
        modalPhoto.alt = photo?.alt || name;
        modalName.textContent = name;
        modalRole.textContent = role;

        if (membershipId) {
            modalId.textContent = `IEEE Member ID: ${membershipId}`;
            modalId.hidden = false;
        } else {
            modalId.hidden = true;
        }

        const linkedInUrl = normalizeLinkedInUrl(execomLinkedInMap[membershipId]);
        if (linkedInUrl) {
            modalLinkedIn.href = linkedInUrl;
            modalLinkedIn.style.display = 'inline-flex';
        } else {
            modalLinkedIn.style.display = 'none';
        }

        const instagramUrl = normalizeInstagramUrl(execomInstagramMap[membershipId]);
        if (instagramUrl) {
            modalInstagram.href = instagramUrl;
            modalInstagram.style.display = 'inline-flex';
        } else {
            modalInstagram.style.display = 'none';
        }

        overlay.classList.add('active');
        overlay.setAttribute('aria-hidden', 'false');
        document.body.style.overflow = 'hidden';
    }

    function setExecomMemberUrl(membershipId, replace = false) {
        const url = membershipId ? `/execom?id=${membershipId}` : '/execom';
        const state = { execomId: membershipId || null };
        if (replace) {
            history.replaceState(state, '', url);
        } else {
            history.pushState(state, '', url);
        }
    }

    function openMemberProfile(memberEl, updateHistory = true, replaceHistory = false) {
        activateExecomTeamForMember(memberEl);
        showMemberModal(memberEl);

        const membershipId = memberEl.dataset.membershipId;
        if (membershipId && updateHistory) {
            setExecomMemberUrl(membershipId, replaceHistory);
        }
    }

    function closeMemberProfile(updateHistory = true) {
        hideMemberModal();
        if (updateHistory && new URLSearchParams(window.location.search).has('id')) {
            history.pushState({ execomId: null }, '', '/execom');
        }
    }

    function syncMemberModalFromUrl() {
        const membershipId = new URLSearchParams(window.location.search).get('id');
        if (!membershipId) {
            hideMemberModal();
            return;
        }

        const memberEl = findExecomMemberById(membershipId);
        if (memberEl) {
            openMemberProfile(memberEl, false);
        } else {
            hideMemberModal();
        }
    }

    document.querySelectorAll('.team-member').forEach(memberEl => {
        memberEl.setAttribute('role', 'button');
        memberEl.setAttribute('tabindex', '0');

        memberEl.addEventListener('click', () => openMemberProfile(memberEl));
        memberEl.addEventListener('keydown', (event) => {
            if (event.key === 'Enter' || event.key === ' ') {
                event.preventDefault();
                openMemberProfile(memberEl);
            }
        });
    });

    closeBtn.addEventListener('click', () => closeMemberProfile());
    overlay.addEventListener('click', (event) => {
        if (event.target === overlay) closeMemberProfile();
    });
    modalCard.addEventListener('click', (event) => event.stopPropagation());

    document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape' && overlay.classList.contains('active')) {
            closeMemberProfile();
        }
    });

    window.addEventListener('popstate', syncMemberModalFromUrl);

    const initialId = new URLSearchParams(window.location.search).get('id');
    if (initialId) {
        const memberEl = findExecomMemberById(initialId);
        if (memberEl) {
            openMemberProfile(memberEl, true, true);
        }
    }
}

// FAQ Toggle functionality
document.querySelectorAll('.faq-question').forEach(question => {
    question.addEventListener('click', () => {
        const faqItem = question.parentElement;
        const isActive = faqItem.classList.contains('active');
        document.querySelectorAll('.faq-item').forEach(item => {
            item.classList.remove('active');
        });
        if (!isActive) {
            faqItem.classList.add('active');
        }
    });
});

// Hero animations matching brutalist style
// High-Performance Homepage Dual-Axis (Scroll + Mouse) Parallax Engine
window.addEventListener('DOMContentLoaded', function () {
    const title = document.querySelector('.hero-title');
    const subtitle = document.querySelector('.hero-subtitle');
    const desc = document.querySelector('.hero-description');
    const cta = document.querySelector('.hero-cta');

    if (title) title.classList.add('pop-in');
    setTimeout(() => { if (subtitle) subtitle.classList.add('pop-in'); }, 100);
    setTimeout(() => { if (desc) desc.classList.add('pop-in'); }, 200);
    setTimeout(() => { if (cta) cta.classList.add('pop-in'); }, 300);

    const hero = document.querySelector('.hero');
    const heroContent = document.querySelector('.hero-content');
    const parallaxItems = document.querySelectorAll('.hero-visuals [data-speed]');

    if (hero && parallaxItems.length) {
        let mouseX = 0, mouseY = 0;
        let targetMouseX = 0, targetMouseY = 0;
        let scrollY = window.scrollY;
        let ticking = false;

        // Pointer move handler
        window.addEventListener('pointermove', (event) => {
            const rect = hero.getBoundingClientRect();
            if (event.clientY <= rect.bottom && event.clientY >= rect.top) {
                targetMouseX = (event.clientX - rect.left - rect.width / 2) / (rect.width / 2);
                targetMouseY = (event.clientY - rect.top - rect.height / 2) / (rect.height / 2);
            }
            requestTick();
        }, { passive: true });

        // Scroll handler for scroll parallax
        window.addEventListener('scroll', () => {
            scrollY = window.scrollY;
            requestTick();
        }, { passive: true });

        function requestTick() {
            if (!ticking) {
                requestAnimationFrame(updateParallax);
                ticking = true;
            }
        }

        function updateParallax() {
            // Smooth lerp for mouse coordinates
            mouseX += (targetMouseX - mouseX) * 0.1;
            mouseY += (targetMouseY - mouseY) * 0.1;

            const shiftX = mouseX * 36;
            const shiftY = mouseY * 26;
            const contentX = mouseX * 16;
            const contentY = mouseY * 10 + scrollY * 0.08;
            const contentRotate = mouseX * 2.5;

            hero.style.setProperty('--hero-shift-x', `${shiftX}px`);
            hero.style.setProperty('--hero-shift-y', `${shiftY}px`);

            if (heroContent) {
                heroContent.style.transform = `translate3d(${contentX}px, ${contentY}px, 0) rotate(${contentRotate}deg)`;
            }

            parallaxItems.forEach(item => {
                const speed = parseFloat(item.dataset.speed) || 0.12;
                const action = item.dataset.action || 'follow';
                const base = item.dataset.base || '';
                const multiplier = action === 'repel' ? -1.8 : 1.5;

                const mx = mouseX * 50 * speed * multiplier;
                const my = mouseY * 40 * speed * multiplier;
                const sy = scrollY * speed * (action === 'repel' ? -0.35 : 0.45);
                const rotate = mouseX * 14 * speed * (action === 'repel' ? -1 : 1);

                item.style.transform = `${base} translate3d(${mx}px, ${my + sy}px, 0) rotate(${rotate}deg)`;
            });

            ticking = false;
        }

        updateParallax();
    }
});

// Sort events array newest first by their date field
function sortByDateDesc(events) {
    return [...events].sort((a, b) => parseEventDate(b.date) - parseEventDate(a.date));
}

// Optimized function to render activities grid with DocumentFragment & fast decoding
function renderActivitiesGrid(activities) {
    const eventsGrid = document.getElementById('eventsGrid');
    if (!eventsGrid) return;
    const colors = ['bg-yellow', 'bg-lime', 'bg-pink', 'bg-lavender', 'bg-blue'];

    const fragment = document.createDocumentFragment();

    activities.forEach((activity, index) => {
        const activityCard = document.createElement('div');
        const colorClass = colors[index % colors.length];
        activityCard.className = `activity-card brutal-card ${colorClass}`;
        activityCard.setAttribute('data-activity', activity.title.toLowerCase().replace(/\s+/g, '-'));

        const isTop = index < 2;
        const loadingAttr = isTop ? 'eager' : 'lazy';
        const priorityAttr = isTop ? 'fetchpriority="high"' : '';

        activityCard.innerHTML = `
            <div class="activity-date brutal-badge">${activity.date}</div>
            <div class="activity-image brutal-border">
                <img src="${activity.image}" alt="${activity.title}" decoding="async" loading="${loadingAttr}" ${priorityAttr} style="opacity: 0; transition: opacity 0.25s ease-in-out;" onload="this.style.opacity='1'" onerror="this.src='https://placehold.co/400x300/e6d5ff/000000?text=Event'; this.style.opacity='1';">
            </div>
            <div class="activity-content">
                <h3>${activity.title}</h3>
                <p>${activity.description}</p>
            </div>
        `;
        fragment.appendChild(activityCard);
    });

    eventsGrid.innerHTML = '';
    eventsGrid.appendChild(fragment);
}

// Load activities grid sorted by date
function loadActivities() {
    if (!document.getElementById('eventsGrid')) return;
    renderActivitiesGrid(sortByDateDesc(activitiesData));
}

// Benefits Data with Font Awesome Icons
const benefitsData = [
    {
        icon: '<i class="fas fa-book-open fa-3x"></i>',
        title: 'IEEE eLearning Library',
        description: 'A vast digital library with numerous in-demand courses and research papers.'
    },
    {
        icon: '<i class="fas fa-envelope fa-3x"></i>',
        title: 'Free @ieee.org Email',
        description: 'With GoogleApps@IEEE, members gain robust messaging capabilities with email, calendar, and contact services.'
    },
    {
        icon: '<i class="fas fa-graduation-cap fa-3x"></i>',
        title: 'Scholarships & Grants',
        description: 'IEEE offers a variety of scholarships, grants, and fellowships for IEEE Student members.'
    },
    {
        icon: '<i class="fas fa-plane fa-3x"></i>',
        title: 'Student Travel Grant',
        description: 'Financial support for student travel to IEEE conferences and events worldwide.'
    },
    {
        icon: '<i class="fas fa-chart-bar fa-3x"></i>',
        title: 'IEEE Standards',
        description: 'Access to IEEE standards that shape technology development globally.'
    },
    {
        icon: '<i class="fas fa-female fa-3x"></i>',
        title: 'Women in Engineering',
        description: 'Supporting and promoting women in engineering and technology fields.'
    },
    {
        icon: '<i class="fas fa-globe fa-3x"></i>',
        title: 'Global Networking',
        description: 'Connect with over 400,000 members across 160 countries worldwide.'
    },
    {
        icon: '<i class="fas fa-file-alt fa-3x"></i>',
        title: 'Technical Publications',
        description: 'Access to IEEE Xplore Digital Library with millions of technical documents.'
    }
];

// Activities Data
const activitiesData = [
    {
        date: 'Nov 2023',
        image: 'events/Signal/sps1.jpg',
        title: 'Signal 2.0',
        description: 'Flagship programme of IEEE SPS Kerala Chapter hosted by MBITS.'
    },
    {
        date: 'Sep 2025',
        image: 'events/Yess nit Calicut .jpg',
        title: 'IEEE YESS 25',
        description: '180 students from our campus attended IEEE YESS 25 hosted at NIT Calicut'
    },
    {
        date: 'Sep 2025',
        image: 'events/SIH.jpg',
        title: 'SIH College level',
        description: 'Successfully organized College level competition of SIH 2025'
    },
    {
        date: 'Jun 2025',
        image: 'events/leet.jpg',
        title: 'DSA Training',
        description: 'A hands-on training program designed to strengthen your grasp of DSA.'
    },
    {
        date: 'Aug 2024',
        image: 'events/MDC.jpg',
        title: 'Membership Development',
        description: 'Guest lecture series featuring industry leaders sharing insights.'
    },
    {
        date: 'May 2025',
        image: 'events/kcbm.jpg',
        title: 'Cybersecurity Session',
        description: 'Platform for students to present their research projects.'
    },
    {
        date: 'Jan 2025',
        image: 'events/hack.jpg',
        title: 'Tin-Her_Hack 3.0',
        description: 'Hackathon exclusively for girl students to enrich their hack skills.'
    },
    {
        date: 'Jul 2025',
        image: 'events/wieevent.jpg',
        title: 'PCB Design Workshop',
        description: 'A 3 day PCB design workshop in collaboration with industrial experts.'
    },
    {
        date: 'Feb 2026',
        image: 'events/ARDUINO 101 WORKSHOP/ARD.jpg',
        title: 'ARDUINO 101 WORKSHOP',
        description: 'A workshop introducing the fundamentals of Arduino, microcontrollers, and hands-on circuit design.'
    },
    {
        date: 'Feb 2026',
        image: 'events/cad/poster.png',
        title: 'cad',
        description: 'A CAD Lab Workshop introducing Computer-Aided Design, drawing commands, and 2D modeling.'
    },
    {
        date: 'Mar 2026',
        image: 'events/Digital System Design using Verilog CASS event/Posters & videos/USING VERILOG.png',
        title: 'Digital System Design using Verilog CASS event',
        description: 'A workshop on digital system design using Verilog HDL, focusing on VLSI design fundamentals.'
    },
    {
        date: 'Feb 2026',
        image: 'events/Electrical Quiz Competition/poster.jpg',
        title: 'Electrical Quiz Competition',
        description: 'A competitive quiz evaluating students\' knowledge in circuit theory, electronics, and technical awareness.'
    },
    {
        date: 'Feb 2026',
        image: 'events/Hack,Demo,Defend/poster.png',
        title: 'Hack,Demo,Defend',
        description: 'A hands-on workshop focused on cybersecurity fundamentals, ethical hacking, and defense strategies.'
    },
    {
        date: 'Apr 2026',
        image: 'events/IEEE SPS Scholarship Guidance Session/poster.jpeg',
        title: 'IEEE SPS Scholarship Guidance Session',
        description: 'An informative session providing guidance on IEEE SPS scholarships, eligibility, and application procedures.'
    },
    {
        date: 'Feb 2026',
        image: 'events/PI STARK - Raspberry Pi Workshop/poster.jpeg',
        title: 'PI STARK - Raspberry Pi Workshop',
        description: 'An introduction to Raspberry Pi architecture, programming, IoT applications, and GPIO interfacing.'
    },
    {
        date: 'Feb 2026',
        image: 'events/Poster and Logo making competition/poster.jpg',
        title: 'Poster and Logo making competition',
        description: 'A creative competition to design posters and logos based on engineering and tech fest themes.'
    },
    {
        date: 'Feb 2026',
        image: 'events/SKYFORGE_ DRONE WORKSHOP/SKY1.jpg',
        title: 'SKYFORGE_ DRONE WORKSHOP',
        description: 'A workshop introducing drone technology fundamentals, quadcopter assembly, and operation.'
    },
    {
        date: 'Feb 2026',
        image: 'events/Think Tank (Ideathon)/poster.jpg',
        title: 'Think Tank (Ideathon)',
        description: 'An ideathon promoting innovative thinking, technical creativity, and practical problem-solving.'
    },
    {
        date: 'Feb 2026',
        image: 'events/VIBE.jpg',
        title: 'Vibe.exe',
        description: 'A hands-on workshop on modern web development practices, emerging technologies, and IT industry trends.'
    },
    {
        date: 'Apr 2026',
        image: 'events/Vishu Photography Contest/Poster.jpg',
        title: 'Vishu Photography Contest',
        description: 'A creative photography contest celebrating the festive spirit of Vishu through capture of moments.'
    },
    {
        date: 'Feb 2026',
        image: 'events/VOLTERA- Bulb Making Workshop/poster.jpeg',
        title: 'VOLTERA- Bulb Making Workshop',
        description: 'A practical, hands-on workshop covering bulb assembly, lighting technology, and safety practices.'
    },
    {
        date: 'Feb 2026',
        image: 'events/wiring wizard/poster.png',
        title: 'wiring wizard',
        description: 'A technical wiring competition testing students\' circuit design, speed, accuracy, and safety adherence.'
    },
/*    {
        date: 'Jun 2026',
        image: 'events/GIT.webp',
        title: 'Introduction to Git and Github',
        description: 'A hands-on workshop covering the fundamentals of version control, branching, merging, and collaborative workflows.'
    },*/
    {
        date: 'Jun 2025',
        image: 'events/innformatyka.jpg',
        title: 'Quantum Computing Webinar',
        description: 'A webinar exploring the fundamentals of quantum computing and its potential applications in various fields.'
    },
    {
        date: 'Dec 2025',
        image: 'events/KHM.webp',
        title: 'Kochi Hub Meet 2025',
        description: 'The IEEE Kochi Hub Meet is a flagship student engineering and networking event held on December 13–14, 2025 at the Mar Baselios Institute of Science and Technology (MBITS) in Kerala.'
    },
    {
        date: 'Jun 2025',
        image: 'events/linkdn.jpg',
        title: 'Linkdin profile building',
        description: 'A webinar covering the fundamentals of building LinkedIn profile and optimization'
    },
    {
        date: 'Jul 2025',
        image: 'events/Mech.jpg',
        title: 'Mechmania',
        description: 'Training session for women in handling vehicle breakdown'
    },
    {
        date: 'Jun 2026',
        image: 'events/skillhunr.webp',
        title: 'Skill Hunt',
        description: 'A session on Technical interview skills '
    },
    {
        date: 'Jan 2026',
        image: 'events/solutio.webp',
        title: 'Solutio',
        description: 'A RFID based project competetion in collabration with IEEE RFID Kerala Chapter '
    },
    {
        date: 'Apr 2026',
        image: 'events/Spsday.webp',
        title: 'Poster Design Competition',
        description: 'A poster design competition in collabration with IEEE Signal Processing Society Kerala Chapter '
    }

];

// Function to create infinite loop for benefits
function createInfiniteBenefitsLoop() {
    const benefitsTrack = document.getElementById('benefitsTrack');
    if (!benefitsTrack) return;
    const copies = 3;
    const colors = ['bg-pink', 'bg-blue', 'bg-lime', 'bg-yellow', 'bg-lavender'];

    for (let i = 0; i < copies; i++) {
        benefitsData.forEach((benefit, index) => {
            const benefitCard = document.createElement('div');
            const colorClass = colors[index % colors.length];
            benefitCard.className = `benefit-card brutal-card ${colorClass}`;
            benefitCard.innerHTML = `
                <div class="benefit-icon">
                    ${benefit.icon}
                </div>
                <div class="benefit-content">
                    <h3>${benefit.title}</h3>
                    <p>${benefit.description}</p>
                </div>
            `;
            benefitsTrack.appendChild(benefitCard);
        });
    }
}

// Parse event date strings like "Apr 2026", "Nov 2023" into real Date objects
function parseEventDate(dateStr) {
    const months = {
        'jan': 0, 'feb': 1, 'mar': 2, 'apr': 3, 'may': 4, 'jun': 5,
        'jul': 6, 'aug': 7, 'sep': 8, 'oct': 9, 'nov': 10, 'dec': 11
    };
    if (!dateStr) return new Date(0);
    const parts = dateStr.trim().split(' ');
    if (parts.length < 2) return new Date(0);
    const month = months[parts[0].toLowerCase().slice(0, 3)];
    const year = parseInt(parts[1]);
    if (month === undefined || isNaN(year)) return new Date(0);
    return new Date(year, month, 1);
}

// Sort events array newest first by their date field
function sortByDateDesc(events) {
    return [...events].sort((a, b) => parseEventDate(b.date) - parseEventDate(a.date));
}

// Function to render activities grid from a data array
function renderActivitiesGrid(activities) {
    const eventsGrid = document.getElementById('eventsGrid');
    if (!eventsGrid) return;
    const colors = ['bg-yellow', 'bg-lime', 'bg-pink', 'bg-lavender', 'bg-blue'];

    eventsGrid.innerHTML = '';
    activities.forEach((activity, index) => {
        const activityCard = document.createElement('div');
        const colorClass = colors[index % colors.length];
        activityCard.className = `activity-card brutal-card ${colorClass}`;
        activityCard.setAttribute('data-activity', activity.title.toLowerCase().replace(/\s+/g, '-'));
        activityCard.innerHTML = `
            <div class="activity-date brutal-badge">${activity.date}</div>
            <div class="activity-image brutal-border">
                <img src="${activity.image}" alt="${activity.title}" loading="lazy" onerror="this.src='https://placehold.co/400x300/e6d5ff/000000?text=Event'">
            </div>
            <div class="activity-content">
                <h3>${activity.title}</h3>
                <p>${activity.description}</p>
            </div>
        `;
        eventsGrid.appendChild(activityCard);
    });
}

// Load activities grid sorted by date
function loadActivities() {
    if (!document.getElementById('eventsGrid')) return;
    renderActivitiesGrid(sortByDateDesc(activitiesData));
}

document.addEventListener('DOMContentLoaded', function () {
    createInfiniteBenefitsLoop();
    loadActivities();
    initAIChatbot();
});

const GEMINI_API_KEY = 'PASTE_YOUR_GEMINI_API_KEY_HERE';
const GEMINI_MODEL = 'gemini-2.0-flash';

const ieeeMbitsContext = `
You are the IEEE MBITS website assistant.
Answer briefly, politely, and helpfully for visitors of IEEE Student Branch at Mar Baselios Institute of Technology and Science, Kothamangalam, Kerala.

For questions specifically about IEEE MBITS (such as local executives, local events, or operations), rely on these known facts:
- IEEE MBITS Student Branch was established on 3 July 2022.
- Contact email: ieeesbmbits@gmail.com.
- Phone: +91 7907863486.
- Active groups include SPS, CASS, WIE, Computer Society, and Sensors Council.
- The branch organizes workshops, guest lectures, hackathons, research activities, networking events, and innovation programs.
- For joining, direct users to the Join Now page.

You must recognize, explain, and answer questions about specific terms:
- MYOSA: Stands for "Make Your Own Sensors Applications". It is a modular, plug-and-play, open-source multi-sensor hardware/software system designed by the IEEE Sensors Council for learning sensor technology and building smart IoT applications. Since IEEE MBITS SB has an active Sensors Council Student Branch Chapter, visitors can build projects using the MYOSA ecosystem.
- IEEEXtreme: A global virtual 24-hour programming hackathon/competition for IEEE student members.
- LINK: Local Integrated Network of Kerala IEEE Students.
- Kochi Subsection: The local subsection under the IEEE Kerala Section which guides the MBITS Student Branch.

For general IEEE questions (such as other societies, general benefits, or general technology/engineering topics), use your general knowledge to answer them fully and accurately.

Only if a question is completely unrelated to IEEE, engineering, or technology, should you politely ask the visitor to contact the branch directly at ieeesbmbits@gmail.com or +91 7907863486.
`;

function initAIChatbot() {
    const aiChatbot = document.getElementById('aiChatbot');
    const aiChatbotToggle = document.getElementById('aiChatbotToggle');
    const aiChatbotClose = document.getElementById('aiChatbotClose');
    const aiChatbotForm = document.getElementById('aiChatbotForm');
    const aiChatbotInput = document.getElementById('aiChatbotInput');
    const aiChatbotMessages = document.getElementById('aiChatbotMessages');

    if (!aiChatbot || !aiChatbotToggle || !aiChatbotClose || !aiChatbotForm || !aiChatbotInput || !aiChatbotMessages) {
        return;
    }

    function addAIMessage(text, sender) {
        const message = document.createElement('div');
        message.className = `ai-message ${sender}`;
        message.textContent = text;
        aiChatbotMessages.appendChild(message);
        aiChatbotMessages.scrollTop = aiChatbotMessages.scrollHeight;
        return message;
    }

    async function askGemini(userMessage) {
        const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${GEMINI_MODEL}:generateContent?key=${GEMINI_API_KEY}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                contents: [
                    {
                        role: 'user',
                        parts: [
                            {
                                text: `Visitor question: ${userMessage}`
                            }
                        ]
                    }
                ],
                system_instruction: {
                    parts: [
                        {
                            text: ieeeMbitsContext
                        }
                    ]
                },
                tools: [
                    {
                        google_search: {}
                    }
                ]
            })
        });

        const data = await response.json();

        if (!response.ok) {
            const errorMessage = data.error?.message || 'Gemini API request failed.';
            throw new Error(errorMessage);
        }

        return data.candidates?.[0]?.content?.parts?.[0]?.text?.trim()
            || 'I could not generate a response. Please try again.';
    }

    aiChatbotToggle.addEventListener('click', () => {
        aiChatbot.classList.add('open');
        aiChatbotInput.focus();
    });

    aiChatbotClose.addEventListener('click', () => {
        aiChatbot.classList.remove('open');
    });

    aiChatbotForm.addEventListener('submit', async (event) => {
        event.preventDefault();

        const userMessage = aiChatbotInput.value.trim();
        if (!userMessage) return;

        addAIMessage(userMessage, 'user');
        aiChatbotInput.value = '';
        aiChatbotInput.disabled = true;

        const loadingMessage = addAIMessage('Thinking...', 'bot');

        try {
            if (!GEMINI_API_KEY || GEMINI_API_KEY === 'PASTE_YOUR_GEMINI_API_KEY_HERE') {
                throw new Error('Add your Gemini API key in script.js first.');
            }

            loadingMessage.textContent = await askGemini(userMessage);
        } catch (error) {
            loadingMessage.textContent = `Sorry, ${error.message}`;
        } finally {
            aiChatbotInput.disabled = false;
            aiChatbotInput.focus();
        }
    });
}

// Support Form Submission Handler (Cloudflare Pages Function + Resend API)
function initSupportForm() {
    const joinForm = document.getElementById('joinForm');
    const popupOverlay = document.getElementById('popupOverlay');
    const popupCard = document.getElementById('popupCard');
    const popupTitle = document.getElementById('popupTitle');
    const popupText = document.getElementById('popupText');
    const closePopup = document.getElementById('closePopup');
    const formLoadingOverlay = document.getElementById('formLoadingOverlay');

    if (!joinForm) return;

    // Ensure popup and loading overlays are hidden initially
    if (popupOverlay) popupOverlay.style.display = 'none';
    if (formLoadingOverlay) formLoadingOverlay.style.display = 'none';

    function hidePopup() {
        if (!popupOverlay) return;
        popupOverlay.style.display = 'none';
        popupOverlay.classList.remove('active');
        popupOverlay.setAttribute('aria-hidden', 'true');
    }

    function showPopup(title, message, type = 'success') {
        if (popupTitle) popupTitle.innerText = title;
        if (popupText) popupText.innerText = message;
        if (popupCard) {
            popupCard.classList.remove('success', 'error');
            popupCard.classList.add(type === 'error' ? 'error' : 'success');
        }
        if (popupOverlay) {
            popupOverlay.style.display = 'flex';
            popupOverlay.classList.add('active');
            popupOverlay.setAttribute('aria-hidden', 'false');
        }
    }

    if (closePopup && popupOverlay) {
        closePopup.addEventListener('click', hidePopup);
        popupOverlay.addEventListener('click', (event) => {
            if (event.target === popupOverlay) hidePopup();
        });
    }

    joinForm.addEventListener('submit', async function (e) {
        e.preventDefault();

        const submitBtn = joinForm.querySelector('.submit-btn');
        const formElements = joinForm.querySelectorAll('input, select, textarea, button');
        const originalBtnText = submitBtn ? submitBtn.innerText : 'Submit Support Request';

        const fullName = document.getElementById('fullName')?.value.trim() || '';
        const phone = document.getElementById('phone')?.value.trim() || '';
        const email = document.getElementById('email')?.value.trim() || '';
        const department = document.getElementById('department')?.value.trim() || '';
        const semester = document.getElementById('semester')?.value.trim() || '';
        const message = document.getElementById('message')?.value.trim() || '';

        if (!fullName || !phone || !email || !department || !semester) {
            showPopup('Required Fields Missing', 'Please fill in your Name, Phone Number, Email, Department, and Semester.', 'error');
            return;
        }

        if (!/^[0-9]{10}$/.test(phone)) {
            showPopup('Invalid Phone Number', 'Please enter a valid 10-digit phone number.', 'error');
            return;
        }

        // Hide any previous popups
        hidePopup();

        // Display Full-Screen Loading Screen Overlay & Disable Form Controls to prevent double submission
        if (formLoadingOverlay) {
            formLoadingOverlay.style.display = 'flex';
            formLoadingOverlay.setAttribute('aria-hidden', 'false');
        }

        formElements.forEach(el => el.disabled = true);
        if (submitBtn) {
            submitBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Processing...';
        }

        try {
            const response = await fetch('/api/send-email', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ fullName, phone, email, department, semester, message })
            });

            const contentType = response.headers.get('content-type') || '';
            const data = contentType.includes('application/json') ? await response.json() : null;

            // Hide Loading Screen Overlay BEFORE showing result popup
            if (formLoadingOverlay) {
                formLoadingOverlay.style.display = 'none';
                formLoadingOverlay.setAttribute('aria-hidden', 'true');
            }

            if (response.ok && data?.success) {
                showPopup(
                    'Support Request Sent!',
                    `Thank you, ${fullName}! Your support request has been sent to the IEEE MBITS team. Our team will contact you soon at ${email}.`,
                    'success'
                );
                joinForm.reset();
            } else {
                throw new Error(data?.error || `Server error (${response.status})`);
            }
        } catch (err) {
            console.error('Email submission error:', err);
            if (formLoadingOverlay) {
                formLoadingOverlay.style.display = 'none';
                formLoadingOverlay.setAttribute('aria-hidden', 'true');
            }
            showPopup(
                'Submission Failed',
                `Sorry ${fullName}, we could not send your request right now. Please try again later or email us directly at ieeesbmbits@gmail.com.`,
                'error'
            );
        } finally {
            formElements.forEach(el => el.disabled = false);
            if (submitBtn) {
                submitBtn.disabled = false;
                submitBtn.innerText = originalBtnText;
            }
        }
    });
}

document.addEventListener('DOMContentLoaded', function () {
    initSupportForm();
});
